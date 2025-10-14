import uuid
from typing import Annotated, List
from fastapi import FastAPI, status, Response, HTTPException
from fastapi.params import Depends
from sqlmodel import Session
from collections.abc import Generator
from blog.schemas import BlogCreate, ShowBlog, Users, ShowUser
from .database import init_db, engine, SessionDep
from .models import Blog, User
from .hashing import Hash
from .routers import blog, user, authentication

init_db(Session)

# def get_db() -> Generator[Session, None, None]:
#     with Session(engine) as session:
#         yield session
#
# SessionDep = Annotated[Session, Depends(get_db)]

app = FastAPI()

app.include_router(authentication.router)
app.include_router(blog.router)
app.include_router(user.router)

# @app.post("/blog", status_code=status.HTTP_201_CREATED, tags=["Blogs"])
# def create(request: BlogCreate, session: SessionDep):
#     new_blog = Blog(title=request.title, body=request.body, user_id="9f990afd-21db-4f52-9b6b-f0a21b20b565")
#     session.add(new_blog)
#     session.commit()
#     session.refresh(new_blog)
#     return new_blog

# @app.get("/blogs", response_model=List[ShowBlog], tags=["Blogs"])
# def all_blogs(session: SessionDep):
#     return session.query(Blog).all()

# @app.get("/blog/{id}", status_code=status.HTTP_200_OK, response_model=ShowBlog, tags=["Blogs"])
# def blog_by_id(id: str, response: Response,  session: SessionDep):
#     blog = session.query(Blog).filter(Blog.id == id).first()
#     if not blog:
#         raise HTTPException(status_code=404, detail=f'Blog with id {id} not found')
#         # response.status_code = status.HTTP_404_NOT_FOUND
#         # return {'detail': f'Blog with id {id} not found'}
#     return blog

# @app.put("/blog/{id}", status_code=status.HTTP_202_ACCEPTED, tags=["Blogs"])
# def update_blog_id(id: str, request: BlogCreate, session: SessionDep):
#     blog = session.query(Blog).filter(Blog.id == id)
#     if not blog.first():
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Blog with id {id} not found')
#     blog.update(request.dict(), synchronize_session=False)
#     session.commit()
#     return f"Updated blog with id {id}"

# @app.delete("/blog/{id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Blogs"])
# def delete_blog_by_id(id: str, session: SessionDep):
#     blog = session.query(Blog).filter(Blog.id == id)
#     if not blog.first():
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Blog with id {id} not found')
#     blog.delete(synchronize_session=False)
#     session.commit()
#     return "Deleted"

# @app.post("/user", response_model=ShowUser, tags=["Users"])
# def create_user(request: Users, session: SessionDep):
#     hashedPassword = Hash.bcrypt_hash(request.password)
#     new_user = User(email = request.email, name = request.name, password = hashedPassword)
#     session.add(new_user)
#     session.commit()
#     session.refresh(new_user)
#     return new_user
#
# @app.get("/user/{id}", response_model=ShowUser, tags=["Users"])
# def show_user_by_id(id: str, session: SessionDep):
#     user = session.query(User).filter(User.id == id).first()
#     if not user:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'User with id {id} not found')
#
#     return user