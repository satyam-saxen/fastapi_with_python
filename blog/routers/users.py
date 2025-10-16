from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from blog.database import get_db
from blog.schemas import User, ResponseUser
from blog.repositories import users as userRepository

router = APIRouter(
    prefix="/users",
    tags=['Users']
)

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=ResponseUser)
def create_user(user: User, db: Session = Depends(get_db)):
    return userRepository.create(user, db)

@router.get("/{id}", status_code=status.HTTP_200_OK, response_model=ResponseUser)
def get_user(id: int, db: Session = Depends(get_db)):
    return userRepository.getById(id, db)