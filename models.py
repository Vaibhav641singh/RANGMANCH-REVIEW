from email.policy import default

from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime



class Review(SQLModel,Table=True):
    id:Optional[int]=Field(default=None,primary_key=True)
    play_name:str=Field(index=True)
    rating:str=Field(ge=1,le=5)
    comment:str=Field(max_length=100)
    created_at:datetime=Field(default_factory=datetime.now)


class ReviewCreate(SQLModel):
    play_name:str
    reviewer_name:str
    rating:str
    comment:str


class ReviewRead(SQLModel):
    id:int
    play_name:str
    reviewer_name:str
    rating:str
    comment:str
    created_at:datetime


class ReviewUpdate(SQLModel):
    rating:Optional[int]=Field(default=None,ge=1,le=5)
    comment:Optional[str]=Field(default=None,max_length=100)
