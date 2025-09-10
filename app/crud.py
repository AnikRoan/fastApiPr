
from sqlalchemy.orm import Session
from starlette.exceptions import HTTPException
from starlette.status import HTTP_404_NOT_FOUND

from . import models, oauth2
from sqlalchemy import text

from .dto import PostCreate, UserCreate
from .models import Post, User
from .util import hash_pwd, verify_user
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from sqlalchemy.orm import selectinload


# def get_post(db: Session):
#     result = db.execute(text("""
#                              select *
#                              from posts"""))
#     return result.mappings().all()
def get_post(db: Session, limit:int, skip:int, search:str):
    posts = db.query(Post).options(selectinload(Post.owner)).filter(Post.title.contains(search)).limit(limit).offset(skip).all()
    return posts


def get_post_by_id(db: Session, id: int):
    result = db.execute(text("""
                             select *
                             from posts
                             where id = :id
                             """),
                        {"id": id}
                        )
    return result.mappings().one_or_none()


def get_by_id_alchemy(db: Session, id: int):
    return db.query(Post).filter(Post.id == id).first()


def delete_by_id(db: Session, id: int,owner_id:int):
    post = db.query(Post).filter(Post.id == id).first()
    if post.owner_id == owner_id:
        db.delete(post)
        db.commit()
        return True
    return False


def create_post(db: Session, title: str, rating: int, owner_id:int):
    post = models.Post(title=title, rating=rating, owner_id=owner_id)
    db.add(post)
    db.commit()
    db.refresh(post)
    return post


def update_post(db: Session, post: PostCreate, id: int):
    post_db = db.query(Post).filter(Post.id == id).first()
    if post_db:
        post_db.title = post.title
        post_db.rating = post.rating
        db.commit()
        db.refresh(post_db)
        return post_db
    else:
        return None


def create_user(db: Session, user: UserCreate):
    hashed_pwd = hash_pwd(user.password)
    user.password = hashed_pwd
    create = models.User(**user.model_dump())
    db.add(create)
    db.commit()
    db.refresh(create)
    return create


def is_user_login(db: Session, user_login: OAuth2PasswordRequestForm):
    user = db.query(User).filter(User.email == user_login.username).first()

    if not user:
        raise HTTPException(status_code=HTTP_404_NOT_FOUND, detail="Invalid Cred")

    if not verify_user(user_login.password, user.password):
        raise HTTPException(status_code=HTTP_404_NOT_FOUND, detail="Invalid Cred")
    # create and return token
    access_token = oauth2.create_access_token(data={"user_id": user.id})
    return {"access_token": access_token, "token_type": "bearer"}


def get_owner_posts(db:Session, owner_id:int):
    posts = db.query(Post).filter(Post.owner_id==owner_id).all()
    return posts