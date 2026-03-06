from auth.service import AuthService
from fastapi import Depends
from auth.schema import LoginRequest, RegisterRequest, LoginResponse

class AuthController:

    def __init__(
            self, 
            auth_service: AuthService = Depends()
        ):
        self.auth_service = auth_service

    async def login(self, request: LoginRequest) -> LoginResponse | dict:

        try:
            result = await self.auth_service.login(request)

            if not result:
                return {"error": "Invalid credentials"}
            
            return LoginResponse(**result)
        except Exception as e:
            return {"error": f"Internal server error: {str(e)}"}
    
    async def register(self, request: RegisterRequest):
        return await self.auth_service.register(request)