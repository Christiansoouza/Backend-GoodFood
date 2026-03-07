from dataclasses import dataclass
import os
from dotenv import load_dotenv

def path_env_file() -> str:
	env_path = os.path.join(
		os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
		"dotenvfiles",
		".env"
	)
	if not os.path.exists(env_path):
		raise FileNotFoundError(f"Arquivo .env não encontrado em: {env_path}")
	return env_path

load_dotenv(dotenv_path=path_env_file())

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
	
    def __post_init__(self):
        if not self.SECRET_KEY:
            raise ValueError("SECRET_KEY is required in environment variables")
        if not self.AUDIENCE:
            raise ValueError("AUDIENCE is required in environment variables")
        if not self.ISSUER:
            raise ValueError("ISSUER is required in environment variables")
        if not self.DATABASE_URL:
            raise ValueError("DATABASE_URL is required in environment variables")
        if not self.DATABASE_USER:
            raise ValueError("DATABASE_USER is required in environment variables")
        if not self.DATABASE_PASSWORD:
            raise ValueError("DATABASE_PASSWORD is required in environment variables")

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