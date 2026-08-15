from contextlib import asynccontextmanager
from database import create_tables
from fastapi import FastAPI  

@asynccontextmanager

async def lifespan(app:FastAPI):
    create_tables()
    print("Databse tables created")
    yield
    #shutown cleanuphere
    print("shutting down the app")
    
 
app=FastAPI(
    title="Rangmanch",
    description="Theatre Reviews API",
    lifespan=lifespan
)
@ app.get("/")
def root():
    return{"message": "welcome to the ra ngmanch review API"}
