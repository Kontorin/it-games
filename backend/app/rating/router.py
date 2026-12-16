from fastapi import APIRouter

router = APIRouter(prefix="/api", tags=["rating"])


@router.get("/companies")
async def list_companies_stub():
    """Заглушка рейтинга аккредитованных ИТ-компаний Омской области (guest)."""
    return {"items": [], "total": 0, "status": "stub"}


@router.post("/companies/sync")
async def sync_companies_stub():
    """Заглушка синхронизации реестра компаний из data/Приложение 2.csv (admin)."""
    return {"status": "stub", "message": "companies/sync not implemented yet"}


@router.get("/rating/weights")
async def get_rating_weights_stub():
    """Заглушка получения весовых коэффициентов рейтинга w1..w5 (admin)."""
    return {
        "weights": {
            "w_total_events": 0.2,
            "w_last_year_events": 0.25,
            "w_total_days": 0.15,
            "w_last_year_days": 0.2,
            "w_unique_audiences": 0.2,
        },
        "status": "stub",
    }


@router.put("/rating/weights")
async def update_rating_weights_stub():
    """Заглушка обновления весовых коэффициентов рейтинга w1..w5 (admin)."""
    return {"status": "stub", "message": "rating/weights update not implemented yet"}


@router.get("/sudoku/stats")
async def get_sudoku_stats_stub():
    """Заглушка статистики игрока судоку 3×3 (user_stats)."""
    return {
        "games_played": 0,
        "wins_count": 0,
        "avg_solve_time_sec": 0.0,
        "best_solve_time_sec": None,
        "intellect_rating": 1000,
        "current_streak_days": 0,
        "status": "stub",
    }
