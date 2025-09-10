from app import crud
from app.database import get_db
from app.dto import UserResponse, UserCreate
from sqlalchemy.orm import Session
from fastapi.params import Body, Depends
from fastapi import FastAPI, Response, HTTPException, APIRouter

router = APIRouter(
    prefix="/user",
    tags=["Users"]
)


@router.post("/", response_model=UserResponse)
def create(user: UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user)
