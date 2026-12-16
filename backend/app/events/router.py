from fastapi import APIRouter

router = APIRouter(prefix="/api/events", tags=["events"])


@router.get("")
async def list_events_stub():
    """Заглушка списка мероприятий."""
    return {"items": [], "total": 0, "status": "stub"}


@router.post("/upload")
async def upload_events_stub():
    """Заглушка загрузки мероприятий из .docx."""
    return {"status": "stub", "message": "events/upload not implemented yet"}


@router.post("/{event_id}/approve")
async def approve_event_stub(event_id: int):
    """Заглушка одобрения мероприятия наставником/администратором."""
    return {"id": event_id, "status": "stub", "message": "events/approve not implemented yet"}
