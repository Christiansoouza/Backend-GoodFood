from fastapi import APIRouter

from .controller import AuthController
from .schema import LoginRequest, LoginResponse, RegisterRequest
from .service import AuthService
from fastapi import Depends

router = APIRouter(prefix="/auth", tags=["auth"])


controller = AuthController()

@router.post("/login", response_model=LoginResponse)
async def login(request: LoginRequest, auth_controller: AuthController = Depends()):
    return await auth_controller.login(request)

@router.post("/register")
async def register(request: RegisterRequest, auth_controller: AuthController = Depends()):
    return await auth_controller.register(request)
