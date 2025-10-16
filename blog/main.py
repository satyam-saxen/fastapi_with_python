from fastapi import FastAPI
from .routers import blogs, users, authentication

from blog.database import engine
from . import models

models.Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(authentication.router)
app.include_router(blogs.router)
app.include_router(users.router)
