from fastapi import APIRouter
from auth.controller import AuthController

router = APIRouter(prefix="/auth", tags=["auth"])

auth_controller = AuthController()

@router.post("/login")
async def login():
    return await auth_controller.login()