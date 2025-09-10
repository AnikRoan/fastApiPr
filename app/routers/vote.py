from typing import List, Optional

from fastapi.params import Depends
from starlette.status import HTTP_201_CREATED, HTTP_200_OK, HTTP_204_NO_CONTENT, HTTP_409_CONFLICT, HTTP_404_NOT_FOUND
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.dto import PostResponse, PostCreate, VoteDto
from fastapi import APIRouter, HTTPException

from app.models import Vote
from app.oauth2 import get_current_user

router = APIRouter(
    prefix="/vote",
    tags=["Votes"]
)


@router.post("/", status_code=HTTP_201_CREATED)
def vote_create(vote: VoteDto, db: Session = Depends(get_db), current_user: int = Depends(get_current_user)):
   vote_query = db.query(Vote).filter(Vote.post_id==vote.post_id, Vote.user_id==current_user.id)
   found_vote = vote_query.first()

   if(vote.dir==1):
       if found_vote:
           raise HTTPException(status_code=HTTP_409_CONFLICT,detail="post liked")
       new_vote = Vote(post_id=vote.post_id,user_id=current_user.id)
       db.add(new_vote)
       db.commit()
       return {"message":"successfully"}
   else:
       if not found_vote:
           raise HTTPException(status_code=HTTP_404_NOT_FOUND,detail="not exist")
       vote_query.delete(synchronize_session=False)
       db.commit()
       return {"message":"successfully"}

        
