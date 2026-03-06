
import time
import uuid
import jwt

def generate_access_token(user_data: dict, secret: str) -> str:
    claims = {
        **user_data,
        "iss": "GoodFoodAPI",
        "aud": "GoodFoodClient",
        "exp": int(time.time()) + 900,  # 15 minutos
        "iat": int(time.time()),
        "jti": str(uuid.uuid4()),
    }
    return jwt.encode(claims, secret, algorithm='HS256')

def generate_refresh_token(user_id: int, secret: str) -> str:
    claims = {
        "sub": user_id,
        "type": "refresh",
        "iss": "GoodFoodAPI",
        "aud": "GoodFoodClient",
        "exp": int(time.time()) + 60 * 60 * 24 * 7,  # 7 dias
        "iat": int(time.time()),
        "jti": str(uuid.uuid4()),
    }
    return jwt.encode(claims, secret, algorithm='HS256')


def refresh_access_token_from_refresh(refresh_token: str, secret: str) -> dict:
    try:

        payload = jwt.decode(refresh_token, secret, algorithms=["HS256"], audience="GoodFoodClient")
        if payload.get("type") != "refresh":
            return {"error": "Invalid token type"}
        
        user_id = payload.get("sub")

        claims = {
            "sub": user_id,
            "roles": payload.get("roles", []),
            "permissions": payload.get("permissions", []),
            "iss": "GoodFoodAPI",
            "aud": "GoodFoodClient",
            "exp": int(time.time()) + 900,  # 15 minutos
            "iat": int(time.time()),
            "jti": str(uuid.uuid4()),
        }
        
        access_token = jwt.encode(claims, secret, algorithm='HS256')
        return {"access_token": access_token}
    except jwt.ExpiredSignatureError:
        return {"error": "Refresh token expired"}
    except jwt.InvalidTokenError:
        return {"error": "Invalid refresh token"}