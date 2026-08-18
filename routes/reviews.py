from fastapi import APIRouter, Depends, Query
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


from fastapi import APIRouter,Depends
from sqlmodel  import   Session,select,func
from database import get_session
from models import Review,ReviewCreate,ReviewRead,ReviewUpdate






@router.get("/",response_model=list[ReviewRead])
def list_reviews(
    play_name:str | None= Query(None,description="Filter reviews by play name"),
    skip:int=Query(0,ge=0,description="Number of reviews to skip"),
    limit:int=Query(10,ge=1,le=50,description="Maximum number of reviews to return"),  
    sessions:Session=Depends(get_session)
):
    query=select(Review)
    if play_name:
        query=query.where(Review.play_name==play_name)

    query=query.offset(skip).limit(limit)
    reviews=sessions.exec(query).all()
    return reviews