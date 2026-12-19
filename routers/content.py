from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import get_db
from models import WebsiteContent
from schemas import ContentOut, ContentUpdate
from security import require_admin

router = APIRouter(prefix="/content", tags=["Website content"])


# READ the content
@router.get("", response_model=ContentOut)
def get_content(db: Session = Depends(get_db)):
    content = db.scalars(select(WebsiteContent)).first()
    if content is None:
        raise HTTPException(status_code=404, detail="Website content is not set yet")
    return content


# UPDATE the content (or create it the first time)
@router.put("", response_model=ContentOut, dependencies=[Depends(require_admin)])
def update_content(data: ContentUpdate, db: Session = Depends(get_db)):
    content = db.scalars(select(WebsiteContent)).first()

    if content is None:
        content = WebsiteContent(**data.model_dump())
        db.add(content)
    else:
        for key, value in data.model_dump().items():
            setattr(content, key, value)

    db.commit()
    db.refresh(content)
    return content