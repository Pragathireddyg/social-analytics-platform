from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import schemas, crud
from app.db import get_db

router = APIRouter(prefix="/posts", tags=["Posts"])


@router.post("/")
def create_post(post: schemas.PostCreate, db: Session = Depends(get_db)):
    return crud.create_post(db, post)


@router.get("/")
def get_all_posts(db: Session = Depends(get_db)):
    return crud.get_posts(db)