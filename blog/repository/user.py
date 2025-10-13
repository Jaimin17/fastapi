from fastapi import HTTPException, status
from sqlmodel import Session
from ..hashing import Hash
from ..models import User
from ..schemas import Users

def create_user(request: Users, session: Session):
    hashedPassword = Hash.bcrypt_hash(request.password)
    new_user = User(email=request.email, name=request.name, password=hashedPassword)
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    return new_user

def show_user_by_id(id: str, session: Session):
    user = session.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'User with id {id} not found')

    return user