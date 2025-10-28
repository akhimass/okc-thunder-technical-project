#!/usr/bin/env python
import os, sys, json, django
from datetime import datetime

# Setup Django environment
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "app.settings")
django.setup()

from app import models

DATA_DIR = os.path.join(BASE_DIR, "raw_data")

def load_data():
    # ---- Load Teams ----
    with open(os.path.join(DATA_DIR, "teams.json")) as f:
        teams = json.load(f)
    for t in teams:
        models.Team.objects.update_or_create(
            team_id=t["team_id"],
            defaults={"name": t["name"]}
        )
    print(f"✅ Loaded {len(teams)} teams")

    # ---- Load Players ----
    with open(os.path.join(DATA_DIR, "players.json")) as f:
        players = json.load(f)
    for p in players:
        team = models.Team.objects.get(team_id=p["team_id"])
        models.Player.objects.update_or_create(
            player_id=p["player_id"],
            defaults={
                "name": p["name"],
                "position": p.get("position"),
                "team": team
            }
        )
    print(f"✅ Loaded {len(players)} players")

    # ---- Load Games ----
    # ---- Load Games ----
    with open(os.path.join(DATA_DIR, "games.json")) as f:
        games = json.load(f)

    for g in games:
        # Since JSON lacks team info, assign placeholder teams
        home_team = models.Team.objects.first()
        away_team = models.Team.objects.last()

        models.Game.objects.update_or_create(
            game_id=g.get("id"),
            defaults={
                "date": g.get("date", "2025-01-01"),
                "home_team": home_team,
                "away_team": away_team,
                "home_score": None,
                "away_score": None,
            }
        )

    print(f"✅ Loaded {len(games)} games (placeholder teams used)")

if __name__ == "__main__":
    load_data()