from fastapi import Depends, FastAPI, HTTPException, Response, status, APIRouter
from sqlalchemy.orm import Session
from blog.database import get_db
from blog.schemas import User, ResponseUser, AuthRequest
from blog import models
from blog import hashing

router = APIRouter(
    prefix="/login",
    tags=['Authentication']
)

@router.post("/", status_code=status.HTTP_200_OK)
def login(user: AuthRequest, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if not db_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid Credentials")
    if not hashing.Hash.verify(user.password, db_user.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid Credentials")
    return "Login Successful"