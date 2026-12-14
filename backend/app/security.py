import asyncio
from dataclasses import dataclass
from functools import lru_cache
import jwt
from jwt import PyJWKClient
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import select, text
from sqlalchemy.ext.asyncio import AsyncSession
from .config import settings
from .db import get_db
from .models import User
bearer=HTTPBearer(auto_error=False)
@lru_cache(maxsize=2)
def jwks_client(uri: str): return PyJWKClient(uri,cache_jwk_set=True, lifespan=300)
@dataclass(frozen=True)
class Principal:
    user: User
    google_sub: str
async def current_principal(credentials: HTTPAuthorizationCredentials|None=Depends(bearer),db: AsyncSession=Depends(get_db))->Principal:
    if credentials is None or not settings.google_client_id:
        raise HTTPException(401,"Google authentication is not configured")
    try:
        client=jwks_client("https://www.googleapis.com/oauth2/v3/certs")
        key=await asyncio.to_thread(client.get_signing_key_from_jwt,credentials.credentials)
        claims=jwt.decode(credentials.credentials,key.key,algorithms=["RS256"],audience=settings.google_client_id,
            issuer=["https://accounts.google.com","accounts.google.com"],options={"require":["exp","iat","sub","email"]})
        if claims.get("email_verified") is not True: raise ValueError("email not verified")
    except Exception as exc:
        raise HTTPException(401,"Invalid Google identity token") from exc
    await db.execute(text("SELECT set_config('app.google_sub', :google_sub, true)"),{"google_sub":claims["sub"]})
    user=await db.scalar(select(User).where(User.google_sub==claims["sub"],User.active.is_(True)))
    if user is None: raise HTTPException(403,"User is not provisioned")
    await db.execute(text("SELECT set_config('app.current_user_id', :user_id, true)"),{"user_id":str(user.id)})
    return Principal(user,claims["sub"])
