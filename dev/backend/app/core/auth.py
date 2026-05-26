from datetime import datetime, timedelta, timezone
from typing import Annotated
import os

from fastapi import Cookie, Depends, HTTPException
from jose import JWTError, jwt
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.account import Account

SECRET_KEY   = os.getenv("SECRET_KEY", "dev-secret-key-change-in-production")
ALGORITHM    = "HS256"
COOKIE_NAME  = "mymo_token"
EXPIRE_DAYS  = 7


def create_access_token(user_id: int) -> str:
    expire = datetime.now(timezone.utc) + timedelta(days=EXPIRE_DAYS)
    return jwt.encode({"sub": str(user_id), "exp": expire}, SECRET_KEY, algorithm=ALGORITHM)


def get_current_user(
    mymo_token: Annotated[str | None, Cookie()] = None,
    db: Session = Depends(get_db),
) -> Account:
    if not mymo_token:
        raise HTTPException(status_code=401, detail="NOT AUTHENTICATED")
    try:
        payload  = jwt.decode(mymo_token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id  = int(payload["sub"])
    except (JWTError, KeyError, ValueError):
        raise HTTPException(status_code=401, detail="INVALID TOKEN")
    from app.crud.account import get_account
    user = get_account(db, user_id)
    if not user:
        raise HTTPException(status_code=401, detail="USER NOT FOUND")
    return user


def get_staff_user(
    current_user: Annotated[Account, Depends(get_current_user)],
) -> Account:
    if not (current_user.isstaff or current_user.isadmin):
        raise HTTPException(status_code=403, detail="PERMISSION DENIED")
    return current_user


def get_admin_user(
    current_user: Annotated[Account, Depends(get_current_user)],
) -> Account:
    if not current_user.isadmin:
        raise HTTPException(status_code=403, detail="PERMISSION DENIED")
    return current_user
