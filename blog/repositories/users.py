from fastapi import status, HTTPException
from sqlalchemy.orm import Session
from blog import models
from blog.schemas import User
from blog import hashing

def create(user: User, db: Session):
    new_user = models.User(name=user.name, email=user.email, password=hashing.Hash.bcrypt(user.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def getById(id: int, db: Session):
    user = db.query(models.User).filter(models.User.id == id).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with id {id} not found")
    return user