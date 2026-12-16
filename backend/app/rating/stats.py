"""Derive player metrics from sessions, without changing game state."""
from datetime import datetime, timedelta

from sqlalchemy import MetaData, Table, inspect, select

from .service import OMSK, _date


def player_stats(conn, user_id, today=None):
    today = today or datetime.now(OMSK).date()
    times, days = [], set()
    played = wins = 0
    tables = set(inspect(conn).get_table_names())
    if "game_sessions" in tables:
        meta = MetaData()
        sessions = Table("game_sessions", meta, autoload_with=conn)
        stmt = select(sessions.c.status, sessions.c.solve_time_sec)
        if "grids" in tables:
            grids = Table("grids", meta, autoload_with=conn)
            stmt = stmt.add_columns(grids.c.play_date).outerjoin(
                grids, sessions.c.grid_id == grids.c.id)
        for row in conn.execute(stmt.where(sessions.c.user_id == user_id)).mappings():
            played += 1
            if row["status"] == "won":
                wins += 1
                if row["solve_time_sec"] is not None:
                    times.append(row["solve_time_sec"])
                days.add(_date(row.get("play_date")))
    streak = 0
    cursor = today if today in days else today - timedelta(days=1)
    while cursor in days:
        streak += 1
        cursor -= timedelta(days=1)
    return dict(games_played=played, wins_count=wins,
                avg_solve_time_sec=round(sum(times)/len(times), 2) if times else 0.0,
                best_solve_time_sec=min(times, default=None),
                intellect_rating=1000 + 30*wins + 5*streak, current_streak_days=streak)
