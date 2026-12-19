from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import get_db
from models import ContactMessage
from schemas import MessageCreate, MessageOut
from security import require_admin

router = APIRouter(prefix="/messages", tags=["Contact messages"])


# CREATE: a visitor sends a message
@router.post("", response_model=MessageOut, status_code=status.HTTP_201_CREATED)
def send_message(data: MessageCreate, db: Session = Depends(get_db)):
    message = ContactMessage(**data.model_dump())
    db.add(message)
    db.commit()
    db.refresh(message)
    return message


# READ: the admin sees all messages, newest first
@router.get("", response_model=list[MessageOut], dependencies=[Depends(require_admin)])
def list_messages(db: Session = Depends(get_db)):
    return db.scalars(select(ContactMessage).order_by(ContactMessage.created_at.desc())).all()


# DELETE: the admin deletes a message
@router.delete("/{message_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_admin)])
def delete_message(message_id: int, db: Session = Depends(get_db)):
    message = db.get(ContactMessage, message_id)
    if message is None:
        raise HTTPException(status_code=404, detail="Message not found")
    db.delete(message)
    db.commit()