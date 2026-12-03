import nflreadpy as nfl
import numpy as np
import sqlite3

SEASONS = list(range(2021, 2026))
COLUMNS = [
    "game_id", "play_id", "season", "week", "season_type",
    "posteam", "defteam", "home_team", "away_team", "home_coach", "away_coach",
    "down", "ydstogo", "yardline_100", "qtr", "game_seconds_remaining", "score_differential",
    "play_type", "fourth_down_converted", "desc"]
DECISIONS = {
    "run": "go_for_it",
    "pass": "go_for_it",
    "punt": "punt",
    "field_goal": "field_goal"}
DB_PATH = "fourth_down.db"

pbp = nfl.load_pbp(SEASONS).to_pandas()
pbp = pbp[COLUMNS]
fourth = pbp[pbp['down'] == 4.0]
fourth = fourth[fourth["play_type"].isin(["run", "pass", "punt", "field_goal"])]
fourth["decision"] = fourth["play_type"].map(DECISIONS)
# Fake punts/FGs and botched snaps: the coach actually chose to kick, so exclude them
is_fake = (fourth["decision"] == "go_for_it") & fourth["desc"].str.contains("Punt formation|Field Goal formation", case=False, na=False)
fourth = fourth[~is_fake]
print(fourth["decision"].value_counts())
fourth["coach"] = np.where(fourth["posteam"] == fourth["home_team"], fourth["home_coach"], fourth["away_coach"])
conn = sqlite3.connect(DB_PATH)
fourth.to_sql("fourth_downs", conn, if_exists="replace", index=False)
conn.close()
print(f"Saved {len(fourth)} plays to {DB_PATH}")