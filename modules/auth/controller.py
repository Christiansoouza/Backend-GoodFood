from auth.service import AuthService
from fastapi import Depends

class AuthController:

    def __init__(self, auth_service: AuthService = Depends()):
        self.auth_service = auth_service

    async def login(self):
        return await self.auth_service.login()