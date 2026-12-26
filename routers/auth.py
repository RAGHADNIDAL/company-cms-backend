from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import get_db
from models import User
from schemas import SetPassword, Token
from security import create_access_token, hash_password, read_invite_token, verify_password

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    email = form_data.username.lower()
    user = db.scalars(select(User).where(User.email == email)).first()

    if user is None or user.password_hash is None or not verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not user.is_active:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="This account is deactivated")

    return {"access_token": create_access_token(user.id), "token_type": "bearer"}



@router.post("/set-password", status_code=status.HTTP_204_NO_CONTENT)
def set_password(data: SetPassword, db: Session = Depends(get_db)):
    invalid_link = HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="This invite link is invalid or has expired",
    )

    user_id = read_invite_token(data.token)
    if user_id is None:
        raise invalid_link

    user = db.get(User, user_id)
    if user is None:
        raise invalid_link

    if user.has_password:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="This invite link was already used")

    if not user.is_active:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="This account is deactivated")

    user.password_hash = hash_password(data.password)
    db.commit()