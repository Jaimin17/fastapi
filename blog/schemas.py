from typing import List

from pydantic import BaseModel

class Users(BaseModel):
    name: str
    email: str
    password: str

class BlogCreate(BaseModel):
    title: str
    body: str

class ViewBlog(BaseModel):
    title: str
    body: str


class ShowUser(BaseModel):
    name: str
    email: str
    blogs: List[ViewBlog]


class ShowBlog(BaseModel):
    title: str
    body: str
    creator: ShowUser

    class Config():
        orm_mode = True

class Login(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None