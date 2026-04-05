from sqlalchemy.orm import Session
from app import models, schemas


def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(
        name=user.name,
        email=user.email,
        password=user.password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def create_post(db: Session, post: schemas.PostCreate):
    db_post = models.Post(
        user_id=post.user_id,
        content=post.content
    )
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post


def get_posts(db: Session):
    return db.query(models.Post).all()


def create_reaction(db: Session, reaction: schemas.ReactionCreate):
    db_reaction = models.Reaction(
        post_id=reaction.post_id,
        user_id=reaction.user_id,
        reaction_type=reaction.reaction_type
    )
    db.add(db_reaction)
    db.commit()
    db.refresh(db_reaction)
    return db_reaction