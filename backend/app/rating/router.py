from fastapi import APIRouter

router = APIRouter(prefix="/api", tags=["rating"])


@router.get("/companies")
async def list_companies_stub():
    """Заглушка списка аккредитованных ИТ-компаний."""
    return {"items": [], "total": 0, "status": "stub"}


@router.post("/companies/sync")
async def sync_companies_stub():
    """Заглушка синхронизации реестра компаний из CSV."""
    return {"status": "stub", "message": "companies/sync not implemented yet"}


@router.get("/rating/weights")
async def get_rating_weights_stub():
    """Заглушка получения весов критериев рейтинга."""
    return {"weights": {}, "status": "stub"}


@router.put("/rating/weights")
async def update_rating_weights_stub():
    """Заглушка обновления весов критериев рейтинга."""
    return {"weights": {}, "status": "stub"}
