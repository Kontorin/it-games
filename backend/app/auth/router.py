from fastapi import APIRouter

router = APIRouter(prefix="/api", tags=["auth"])


@router.post("/auth/login")
async def login_stub():
    """Заглушка входа в систему (JWT)."""
    return {"status": "stub", "message": "auth/login not implemented yet"}


@router.get("/users")
async def list_users_stub():
    """Заглушка списка пользователей (admin)."""
    return {"items": [], "total": 0, "status": "stub"}


@router.post("/users")
async def create_user_stub():
    """Заглушка создания пользователя с выбранной ролью (admin)."""
    return {"status": "stub", "message": "users create not implemented yet"}
