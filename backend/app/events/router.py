from fastapi import APIRouter

router = APIRouter(prefix="/api/events", tags=["events"])


@router.get("")
async def list_events_stub():
    """Заглушка списка одобренных мероприятий (guest)."""
    return {"items": [], "total": 0, "nearest_event_id": None, "status": "stub"}


@router.post("")
async def create_event_stub():
    """Заглушка добавления мероприятия (moderator)."""
    return {"status": "stub", "message": "events create not implemented yet"}


@router.put("/{event_id}")
async def update_event_stub(event_id: int):
    """Заглушка редактирования мероприятия (moderator)."""
    return {"id": event_id, "status": "stub", "message": "events update not implemented yet"}


@router.post("/upload")
async def upload_events_stub():
    """Заглушка импорта мероприятий из CSV/JSON (partner -> pending)."""
    return {"status": "stub", "message": "events/upload not implemented yet"}


@router.get("/pending")
async def list_pending_events_stub():
    """Заглушка очереди заявок партнёров на модерацию (moderator)."""
    return {"items": [], "total": 0, "status": "stub"}


@router.patch("/{event_id}/approve")
async def approve_event_stub(event_id: int):
    """Заглушка одобрения заявки партнёра (moderator)."""
    return {"id": event_id, "status": "stub", "message": "events/approve not implemented yet"}
