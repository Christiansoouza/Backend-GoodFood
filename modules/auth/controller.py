from auth.service import AuthService
from fastapi import Depends
from auth.schema import LoginRequest

class AuthController:

    def __init__(
            self, 
            auth_service: AuthService = Depends()
        ):
        self.auth_service = auth_service

    async def login(self, request: LoginRequest):

        #Valida se o usuario existe no banco de dados e se a senha esta correta

        return await self.auth_service.login(request)