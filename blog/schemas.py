from pydantic import BaseModel

class Blog(BaseModel):
    title: str
    body: str

class ResponseBlog(Blog):
    class Config:
        orm_mode = True

class ResponseBlogs(BaseModel):
    title: str
    class Config:
        orm_mode = True

class User(BaseModel):
    name: str
    email: str
    password: str

class AuthRequest(BaseModel):
    email: str
    password: str

class ResponseUser(BaseModel):
    name: str
    email: str
    class Config:
        orm_mode = True

class ResponseBlog(BaseModel):
    title: str
    body: str
    user: ResponseUser
    class Config:
        orm_mode = True