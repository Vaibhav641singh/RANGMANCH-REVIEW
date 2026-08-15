from fastapi import APIRouter, Depends
from sqlmodel import Session,select,func
from database import get_session
from models import Review ,ReviewCreate,ReviewRead,ReviewUpdate
router=APIRouter(prefix="/review",tags=["reviews"])


@router.post("/", response_model=ReviewRead)

def create_review(review:ReviewCreate,sessions:Session=Depends(get_session)):
    """
    Create a new review.
    """
    db_review=Review(**review.model_dump())
    sessions.add(db_review)
    sessions.commit()
    sessions.refresh(db_review)
    return db_review
