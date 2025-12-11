# OKC Thunder – Technical Engineering & Analytics Project

This repository contains my completed implementation for a full-stack technical project designed around real workflows used within the Oklahoma City Thunder’s Data Science & Software Engineering groups.
The project includes backend engineering, database design, API development, and frontend data visualization, aligned with how NBA teams structure internal analytics tools.

The objective of the project was to take raw halfcourt action data, engineer a normalized data environment, compute summary analytics, and expose them through an interactive UI resembling what coaches, analysts, and player-development staff use day-to-day

### Project Overview
This project consists of: 
### 1. Backend Engineering
* Designed a normalized PostgreSQL schema to store and query player event-level data (shots, passes, turnovers, possessions, actions).
* Ingested raw data from backend/raw_data using a repeatable ETL process that avoids duplication and preserves relational integrity.
* Implemented a backend API (PlayerSummary) to:
    *   Aggregate player season totals.
	*	Generate per-action breakdowns.
	*	Return structured summary outputs for frontend consumption.
	*	Added ranking logic to compare a player’s performance metrics against the entire league dataset.
	*	Exported the PostgreSQL database state using pg_dump for reproducibility.

### 2. Frontend Engineering

* The `player-summary` component, which is viewable at http://localhost:4200/player-summary, makes a call to an API endpoint at `/api/v1/playerSummary/{playerID}` that returns player summary data. The player summary data is comprised of the individual shots, passes, and turnovers the player performed in specific halfcourt actions along with their totals across an entire season. 

   * The x and y coordinates of the shots, passes, and turnovers provided are measured in feet
   * The location of each coordinate is relative to the center of the offensive basket, per `court_diagram.jpg` in this repository
   * The set of possible halfcourt actions are:
      * Pick & Roll
      * Isolation
      * Post-up
      * Off-Ball Screen

* Within the `player-summary` component found in `frontend/src/app/player-summary/`, create an interface that describes the data returned from the API.

* Built the Angular component (player-summary) to visualize:
	* Player shot charts.
	* Pass and turnover maps.
	* Halfcourt action summaries.
	* Season totals and league-wide percentile ranks.
	* Created TypeScript interfaces that mirror backend summary responses.
	* Ensured visualizations respected NBA court geometry (coordinates in feet, centered on offensive basket).

# Backend Interface
The Angular UI allows users to:
   * Enter a playerID
   * Query the backend summary
   * View an interactive court diagram annotated with:
     * Shot attempts
     * Makes/misses
     * Pass and turnover locations
     * Action-type groupings

This tool approximates the kind of internal visualization used by NBA analytics teams for film prep, scouting, and player development.

# Frontend Interface
A normalized relational schema was created with tables for:
   * Players
   * Games
   * Events (shots, passes, turnovers)
   * Actions (P&R, ISO, Post-ups, Off-ball Screens)

The design supports:
* One-to-many relationships for event feeds.
* Efficient querying of season totals per action type.
* Modular extension for additional tagging or tracking fields.


# Deployment
The app is Containerized and deployed backend + frontend to Railway using a managed Postgres instance, django backend service, angular frontend service. Connected environments are secure using Railway variables.
Deployment information is documented in INFO.md.
# Application Setup
The app is run on an Angular frontend, Django backend, and a PostgreSQL database.

# AI Transparency
This project incorporates AI assistance responsibly.
A complete list of AI prompts, including model names (e.g., ChatGPT 5 Thinking, Cursor IDE LLM), is stored in the prompts/ directory per OKC Thunder guidelines.

No AI-generated code or text appears in this folder—only the prompts themselves.