from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import schemas, crud
from app.db import get_db

router = APIRouter(prefix="/reactions", tags=["Reactions"])


@router.post("/")
def create_reaction(reaction: schemas.ReactionCreate, db: Session = Depends(get_db)):
    return crud.create_reaction(db, reaction)