from typing import Optional

from pydantic import BaseModel, EmailStr, conint


class PostCreate(BaseModel):
    title: str
    rating: int


# то же самое что в PostCreate но с другим названием
class Post(PostCreate):
    pass

class UserResponse(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        orm_mode = True

class PostResponse(PostCreate):
    owner_id: int
    owner: UserResponse
    pass

    class Config:
        orm_mode = True


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str





class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenDate(BaseModel):
    id: Optional[int] = None

class VoteDto(BaseModel):
    post_id:int
    dir: conint(le=1)
