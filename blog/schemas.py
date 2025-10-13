from pydantic import BaseModel


class BlogCreate(BaseModel):
    title: str
    body: str

class ShowBlog(BaseModel):
    body: str

    class Config():
        orm_mode = True

class Users(BaseModel):
    name: str
    email: str
    password: str