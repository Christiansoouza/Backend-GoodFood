import os
from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    SECRET_KEY: str = Field(..., description="Chave secreta para JWT")
    ALGORITHM: str = Field(..., description="Algoritmo do JWT")
    AUDIENCE: str = Field(..., description="Audiência do JWT")
    ISSUER: str = Field(..., description="Emissor do JWT")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(..., description="Expiração do access token em minutos")
    REFRESH_TOKEN_EXPIRE_DAYS: int = Field(..., description="Expiração do refresh token em dias")
    DATABASE_URL: str = Field(..., description="URL de conexão do banco de dados")
    DATABASE_PORT: int = Field(..., description="Porta do banco de dados")
    DATABASE_USER: str = Field(..., description="Usuário do banco de dados")
    DATABASE_PASSWORD: str = Field(..., description="Senha do banco de dados")

    class Config:
        env_file = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            "dotenvfiles",
            ".env"
        )
        env_file_encoding = 'utf-8'

settings = Settings()
