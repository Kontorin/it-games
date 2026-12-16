from fastapi import APIRouter

router = APIRouter(prefix="/api/sudoku", tags=["sudoku"])


@router.get("/daily")
async def get_daily_grid_stub():
    """Заглушка получения активной сетки 3×3 и колоды из 9 карточек."""
    return {
        "grid_id": 1,
        "play_date": "2026-12-16",
        "row_cats": [],
        "col_cats": [],
        "deck": [],
        "status": "stub",
    }


@router.post("/move")
async def make_move_stub():
    """Заглушка проверки хода в сетке 3×3."""
    return {
        "is_correct": False,
        "explanation": "sudoku/move not implemented yet",
        "game_status": "in_progress",
        "status": "stub",
    }


@router.post("/cards")
async def create_card_stub():
    """Заглушка добавления новой карточки судоку 3×3 (moderator)."""
    return {"status": "stub", "message": "sudoku/cards not implemented yet"}


@router.patch("/cards/{card_id}/approve")
async def approve_card_stub(card_id: int):
    """Заглушка одобрения карточки судоку 3×3 (moderator)."""
    return {"id": card_id, "status": "stub", "message": "sudoku/cards/approve not implemented yet"}
