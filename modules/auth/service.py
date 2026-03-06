from pyjwt import PyJWT
class AuthService:
    
    @staticmethod
    def __generate_tokekn(data: dict) -> str:
        jwt = PyJWT()
        return
    
    @staticmethod
    def __generate_hash(password: str) -> str:
        return password
    
    async def login(self):
        return {"message": "Login successful"}
    
    async def register(self):
        return {"message": "Registration successful"}