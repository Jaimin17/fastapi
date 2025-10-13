from typing import List
from ..schemas import ShowBlog, BlogCreate
from ..database import SessionDep
from ..models import Blog
from fastapi import APIRouter, status, Response, HTTPException
from ..repository import blog

router = APIRouter(
    prefix="/blogs",
    tags=["Blogs"]
)

@router.get("/", response_model=List[ShowBlog])
def all_blogs(session: SessionDep):
    return blog.show_all_blogs(session)

@router.get("/{id}", status_code=status.HTTP_200_OK, response_model=ShowBlog)
def blog_by_id(id: str, response: Response,  session: SessionDep):
    return blog.show_blog_by_id(id, session)

@router.post("/", status_code=status.HTTP_201_CREATED)
def create(request: BlogCreate, session: SessionDep):
    return blog.create_blog(request, session)

@router.put("/{id}", status_code=status.HTTP_202_ACCEPTED)
def update_blog_id(id: str, request: BlogCreate, session: SessionDep):
    return blog.update_blog_by_id(id, request, session)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_blog_by_id(id: str, session: SessionDep):
    return blog.destroy_blog_by_id(id, session)