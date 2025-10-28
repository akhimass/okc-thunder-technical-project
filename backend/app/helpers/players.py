import json
import os
from django.db.models import Sum, Avg
from app import models

def get_player_summary_stats(player_id: str):
    """
    Generates a player summary from DB content for /api/v1/playerSummary/{playerID}.
    Mirrors the structure of sample_summary_data.json using real player, team, and game data.
    """
    pid = int(player_id)

    # Basic player info
    try:
        player = models.Player.objects.select_related('team').get(player_id=pid)
        player_info = {
            "id": player.player_id,
            "name": player.name,
            "team": player.team.name if player.team else None,
            "position": player.position,
        }
    except models.Player.DoesNotExist:
        return {"error": f"Player {player_id} not found"}

    # Aggregate the player’s performance stats
    stats = models.PlayerGameStats.objects.filter(player__player_id=pid)
    totals = stats.aggregate(
        total_points=Sum("points"),
        total_rebounds=Sum("rebounds"),
        total_assists=Sum("assists"),
        total_turnovers=Sum("turnovers"),
        avg_minutes=Avg("minutes"),
        total_fg_attempts=Sum("fg_attempts"),
        total_fg_made=Sum("fg_made"),
        total_three_attempts=Sum("three_attempts"),
        total_three_made=Sum("three_made"),
    )

    # Calculate percentages safely
    fg_percent = round(
        (totals["total_fg_made"] or 0) / (totals["total_fg_attempts"] or 1) * 100, 1
    )
    three_percent = round(
        (totals["total_three_made"] or 0) / (totals["total_three_attempts"] or 1) * 100, 1
    )

    return {
        "player": player_info,
        "totals": {
            "points": totals["total_points"] or 0,
            "rebounds": totals["total_rebounds"] or 0,
            "assists": totals["total_assists"] or 0,
            "turnovers": totals["total_turnovers"] or 0,
            "avg_minutes": round(totals["avg_minutes"] or 0, 1),
            "fg_percent": fg_percent,
            "three_percent": three_percent,
        },
    }


def get_ranks(player_id: str, player_summary: dict):
    """
    Ranks the player's totals against all others in the dataset.
    1 = best (higher positive metric, lower turnovers).
    """
    pid = int(player_id)

    # Aggregate totals for all players
    aggregates = (
        models.PlayerGameStats.objects.values("player__player_id")
        .annotate(
            total_points=Sum("points"),
            total_rebounds=Sum("rebounds"),
            total_assists=Sum("assists"),
            total_turnovers=Sum("turnovers"),
        )
    )

    # Helper to assign ranks
    def rank(metric, reverse=True):
        sorted_players = sorted(aggregates, key=lambda x: x[metric] or 0, reverse=reverse)
        return {p["player__player_id"]: i + 1 for i, p in enumerate(sorted_players)}

    r_points = rank("total_points")
    r_rebounds = rank("total_rebounds")
    r_assists = rank("total_assists")
    r_turnovers = rank("total_turnovers", reverse=False)

    return {
        "pointsRank": r_points.get(pid),
        "reboundsRank": r_rebounds.get(pid),
        "assistsRank": r_assists.get(pid),
        "turnoversRank": r_turnovers.get(pid),
    }