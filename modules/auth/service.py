
import hashlib
from fastapi import Depends
from .utils import generate_access_token, generate_refresh_token, refresh_access_token_from_refresh
from .schema import LoginRequest
from .repository import AuthRepository

class AuthService:
    def __init__(self, auth_repository: AuthRepository = Depends()):
        self.auth_repository = auth_repository
        self.secret = "your_secret_key"
    
    @staticmethod
    def __generate_hash(password: str) -> str:
        """
        Gera um hash SHA256 da senha (simples, troque para bcrypt/passlib depois).
        """
        return hashlib.sha256(password.encode('utf-8')).hexdigest()
    
    @staticmethod
    def __verify_hash(password: str, hashed_password: str) -> bool:
        """
        Verifica se o hash da senha corresponde ao hash armazenado.
        """
        return hashlib.sha256(password.encode('utf-8')).hexdigest() == hashed_password
    
   
    async def login(self, request: LoginRequest) -> dict:
        user_data = {
            "sub": 123,
            "user_id": 123,
            "email": "user@email.com",
            "username": "chris",
            "roles": ["admin", "user"],
            "permissions": ["read", "write"],
            "company_id": 42,
        }
        access_token = generate_access_token(user_data, self.secret)
        refresh_token = generate_refresh_token(user_data["sub"], self.secret)
        return {
            "access_token": access_token,
            "refresh_token": refresh_token
        }


    
    async def register(self):
        return {"message": "Registration successful"}
    
    async def refresh_token(self, refresh_token: str):
        try:
            return refresh_access_token_from_refresh(refresh_token, self.secret)
        except Exception as e:
            return {"error": f"Internal server error: {str(e)}"}