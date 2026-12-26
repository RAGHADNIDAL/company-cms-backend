from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from database import get_db
from models import ContactMessage, Service, User
from email_sender import send_invite_email
from schemas import OverviewOut, UserInvite, UserOut, UserStatusUpdate
from security import create_invite_token, require_admin
router = APIRouter(
    prefix="/admin",
    tags=["Admin"],
    dependencies=[Depends(require_admin)],
)


@router.get("/users", response_model=list[UserOut])
def list_users(db: Session = Depends(get_db)):
    return db.scalars(select(User).order_by(User.id)).all()


def send_invite(user: User) -> None:
    token = create_invite_token(user.id)
    try:
        send_invite_email(user.email, user.name, token)
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Could not send the invite email. Try sending it again.",
        )


@router.post("/users", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def invite_user(data: UserInvite, db: Session = Depends(get_db)):
    email = data.email.lower()

    existing = db.scalars(select(User).where(User.email == email)).first()
    if existing is not None:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email is already registered")

    user = User(name=data.name, email=email)
    db.add(user)
    db.commit()
    db.refresh(user)

    send_invite(user)
    return user


@router.post("/users/{user_id}/invite", status_code=status.HTTP_204_NO_CONTENT)
def resend_invite(user_id: int, db: Session = Depends(get_db)):
    user = db.get(User, user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    if user.has_password:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="This user has already set a password")

    send_invite(user)

@router.patch("/users/{user_id}", response_model=UserOut)
def update_user_status(
    user_id: int,
    data: UserStatusUpdate,
    current_admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    user = db.get(User, user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    if user.id == current_admin.id and not data.is_active:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="You cannot deactivate your own account")

    user.is_active = data.is_active
    db.commit()
    db.refresh(user)
    return user

@router.get("/overview", response_model=OverviewOut)
def get_overview(db: Session = Depends(get_db)):
    return {
        "users": db.scalar(select(func.count()).select_from(User)),
        "active_users": db.scalar(select(func.count()).select_from(User).where(User.is_active.is_(True))),
        "admins": db.scalar(select(func.count()).select_from(User).where(User.role == "admin")),
        "services": db.scalar(select(func.count()).select_from(Service)),
        "messages": db.scalar(select(func.count()).select_from(ContactMessage)),
    }