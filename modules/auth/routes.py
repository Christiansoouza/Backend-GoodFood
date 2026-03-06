from fastapi import APIRouter
from auth.controller import AuthController
from auth.schema import LoginRequest, LoginResponse, RegisterRequest

router = APIRouter(prefix="/auth", tags=["auth"])

auth_controller = AuthController()

@router.post("/login", response_model=LoginResponse)
async def login(request: LoginRequest):
    return await auth_controller.login(request)

@router.post("/register")
async def register(request: RegisterRequest):
    return await auth_controller.register(request)
