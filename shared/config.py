from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Settings:
	SECRET_KEY: str
	ALGORITHM: str
	AUDIENCE: str
	ISSUER: str
	ACCESS_TOKEN_EXPIRE_MINUTES: int
	REFRESH_TOKEN_EXPIRE_DAYS: int
	DATABASE_URL: str
	DATABASE_PORT: int
	DATABASE_USER: str
	DATABASE_PASSWORD: str

def load_config() -> Settings:
	"""Carrega as variáveis de ambiente e retorna um objeto Settings tipado."""
	return Settings(
		SECRET_KEY=os.getenv("SECRET_KEY", ""),
		ALGORITHM=os.getenv("ALGORITHM", "HS256"),
		AUDIENCE=os.getenv("AUDIENCE", ""),
		ISSUER=os.getenv("ISSUER", ""),
		ACCESS_TOKEN_EXPIRE_MINUTES=int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30)),
		REFRESH_TOKEN_EXPIRE_DAYS=int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS", 7)),
		DATABASE_URL=os.getenv("DATABASE_URL", ""),
		DATABASE_PORT=int(os.getenv("DATABASE_PORT", 5432)),
		DATABASE_USER=os.getenv("DATABASE_USER", ""),
		DATABASE_PASSWORD=os.getenv("DATABASE_PASSWORD", "")
	)