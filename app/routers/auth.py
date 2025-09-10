from app import crud
from app.database import get_db
from app.dto import Token
from sqlalchemy.orm import Session
from fastapi.params import Body, Depends
from fastapi import APIRouter
from fastapi.security.oauth2 import OAuth2PasswordRequestForm


router = APIRouter(tags=["Authentication"])


@router.post("/login", response_model=Token)
def login(user_credentials: OAuth2PasswordRequestForm = Depends(), db:Session = Depends(get_db)):
    return crud.is_user_login(db,user_credentials)
