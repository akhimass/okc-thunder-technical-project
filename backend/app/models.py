# -*- coding: utf-8 -*-
from django.db import models
from datetime import date

class Team(models.Model):
    team_id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100)
    abbreviation = models.CharField(max_length=10, null=True, blank=True)
    city = models.CharField(max_length=50, null=True, blank=True)

    def __str__(self):
        return self.name


class Player(models.Model):
    player_id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=50, null=True, blank=True)
    team = models.ForeignKey(Team, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.name


class Game(models.Model):
    game_id = models.IntegerField(primary_key=True)
    date = models.DateField(default=date.today)
    home_team = models.ForeignKey(Team, related_name="home_games", on_delete=models.CASCADE)
    away_team = models.ForeignKey(Team, related_name="away_games", on_delete=models.CASCADE)
    home_score = models.IntegerField(null=True, blank=True)
    away_score = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.home_team} vs {self.away_team} on {self.date}"


class PlayerGameStats(models.Model):
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='game_stats')
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='player_stats')
    minutes = models.FloatField(default=0)
    points = models.IntegerField(default=0)
    rebounds = models.IntegerField(default=0)
    assists = models.IntegerField(default=0)
    steals = models.IntegerField(default=0)
    blocks = models.IntegerField(default=0)
    turnovers = models.IntegerField(default=0)
    fg_attempts = models.IntegerField(default=0)
    fg_made = models.IntegerField(default=0)
    three_attempts = models.IntegerField(default=0)
    three_made = models.IntegerField(default=0)

    class Meta:
        unique_together = ('player', 'game')

    def __str__(self):
        return f"{self.player.name} ({self.game.date})"

class Game(models.Model):
    game_id = models.IntegerField(primary_key=True)
    # CHANGED: Switched to DateField for proper date queries
    date = models.DateField(default=date.today)
    home_team = models.ForeignKey(Team, related_name="home_games", on_delete=models.CASCADE)
    away_team = models.ForeignKey(Team, related_name="away_games", on_delete=models.CASCADE)
    home_score = models.IntegerField(null=True, blank=True)
    away_score = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.home_team} vs {self.away_team} on {self.date}"


class PlayerGameStats(models.Model):
    """Links a player to a specific game with performance stats."""
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='game_stats')
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='player_stats')
    minutes = models.FloatField(default=0)
    points = models.IntegerField(default=0)
    rebounds = models.IntegerField(default=0)
    assists = models.IntegerField(default=0)
    steals = models.IntegerField(default=0)
    blocks = models.IntegerField(default=0)
    turnovers = models.IntegerField(default=0)
    fg_attempts = models.IntegerField(default=0)
    fg_made = models.IntegerField(default=0)
    three_attempts = models.IntegerField(default=0)
    three_made = models.IntegerField(default=0)

    # ADDED: unique_together ensures no duplicate stats for one player in one game
    class Meta:
        unique_together = ('player', 'game')

    def __str__(self):
        return f"{self.player.name} ({self.game.date})"
