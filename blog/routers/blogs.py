from fastapi import APIRouter, Depends, status, HTTPException, Response

from typing import List
from sqlalchemy.orm import Session
from blog.database import get_db
from blog import models
from blog.schemas import ResponseBlogs, Blog, ResponseBlog

router = APIRouter(
    prefix="/blogs",
    tags=['Blogs']
)

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_blog(blog: Blog, db: Session = Depends(get_db)):
    new_blog = models.Blog(title=blog.title, body=blog.body, user_id=1)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

@router.get("/", response_model=List[ResponseBlogs])
def get_blogs(db: Session = Depends(get_db)):
    blogs = db.query(models.Blog).all()
    return blogs

@router.get("/{id}", status_code=status.HTTP_200_OK, response_model=ResponseBlog)
def get_blog(id: int, db: Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()

    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {id} not found")
        # return Response(status_code=status.HTTP_404_NOT_FOUND, content=f"Blog with id {id} not found")
    return blog

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_blog(id: int, db: Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id)

    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {id} not found")
        # return Response(status_code=status.HTTP_404_NOT_FOUND, content=f"Blog with id {id} not found")

    blog.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.put("/{id}", status_code=status.HTTP_202_ACCEPTED)
def update_blog(id: int, updated_blog: Blog, db: Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id)

    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {id} not found")
        # return Response(status_code=status.HTTP_404_NOT_FOUND, content=f"Blog with id {id} not found")

    blog.update({"title": updated_blog.title, "body": updated_blog.body})
    db.commit()
    return "updated"