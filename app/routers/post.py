from typing import List, Optional

from fastapi.params import Depends
from starlette.status import HTTP_201_CREATED, HTTP_200_OK, HTTP_204_NO_CONTENT
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.dto import PostResponse, PostCreate
from fastapi import APIRouter

from app.oauth2 import get_current_user
from app.models import Post, Vote

router = APIRouter(
    prefix="/post",
    tags=["Posts"]
)


@router.get("/", response_model=List[PostResponse])
async def get_posts(db: Session = Depends(get_db),
                    get_current_use: int = Depends(get_current_user),
                    limit: int = 10,
                    skip: int = 0,
                    search: Optional[str] = ""):
    return crud.get_post(db=db, limit=limit, skip=skip, search=search)


@router.get("/owner", response_model=List[PostResponse])
def get_owner_posts(db: Session = Depends(get_db), get_current_use: int = Depends(get_current_user)):
    return crud.get_owner_posts(db=db, owner_id=get_current_use.id)


@router.post("/", status_code=HTTP_201_CREATED)
def create(post: PostCreate, db: Session = Depends(get_db),
           get_current_use: int = Depends(get_current_user)):
    return crud.create_post(db=db, **post.model_dump(), owner_id=get_current_use.id)


@router.get("/{id}", status_code=HTTP_200_OK, response_model=PostResponse)
def get_post_by_id(id: int, db: Session = Depends(get_db), get_current_use: int = Depends(get_current_user)):
    return crud.get_post_by_id(db=db, id=id)


@router.delete("/{id}", status_code=HTTP_204_NO_CONTENT)
def delete_post(id: int, db: Session = Depends(get_db), get_current_use: int = Depends(get_current_user)):
    return crud.delete_by_id(db=db, id=id, owner_id=get_current_use.id)


@router.put("/{id}", status_code=HTTP_200_OK)
def update_post(post: PostCreate, id: int, db: Session = Depends(get_db),
                get_current_use: int = Depends(get_current_user)):
    return crud.update_post(id=id, db=db, post=post)


@router.get("/vote/{post_id}")
def get_post_with_vote(post_id: int, db: Session = Depends(get_db), get_current_use: int = Depends(get_current_user)):
    posts = db.query(Post, Vote.user_id.label("votes")).join(Vote, Vote.post_id == post_id, isouter=True)
    # work with join
    return posts.first()._asdict()
