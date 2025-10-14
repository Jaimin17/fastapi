from fastapi import HTTPException, status
from sqlmodel import Session
from ..models import Blog
from ..schemas import BlogCreate

def show_all_blogs(session: Session):
    return session.query(Blog).all()

def show_blog_by_id(id: str, session: Session):
    blog = session.query(Blog).filter(Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=404, detail=f'Blog with id {id} not found')
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {'detail': f'Blog with id {id} not found'}
    return blog

def create_blog(request: BlogCreate, session: Session):
    new_blog = Blog(title=request.title, body=request.body, user_id="631a2c6d-a2c9-40ed-91bf-bb6a3114faf8")
    session.add(new_blog)
    session.commit()
    session.refresh(new_blog)
    return new_blog

def update_blog_by_id(id: str, request: BlogCreate, session: Session):
    blog = session.query(Blog).filter(Blog.id == id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Blog with id {id} not found')
    blog.update(request.dict(), synchronize_session=False)
    session.commit()
    return f"Updated blog with id {id}"

def destroy_blog_by_id(id: str, session: Session):
    blog = session.query(Blog).filter(Blog.id == id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Blog with id {id} not found')
    blog.delete(synchronize_session=False)
    session.commit()
    return "Deleted"