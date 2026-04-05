from fastapi import FastAPI
from app.db import Base, engine
from app.routes import users, posts, reactions

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Social Analytics Platform API")

app.include_router(users.router)
app.include_router(posts.router)
app.include_router(reactions.router)


@app.get("/")
def root():
    return {"message": "Backend is running successfully"}