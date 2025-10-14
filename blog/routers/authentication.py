from typing import Annotated

from fastapi import APIRouter, HTTPException, status
from fastapi.params import Depends
from fastapi.security import OAuth2PasswordRequestForm

from ..database import SessionDep
from ..models import User
from ..schemas import Login, Token
from ..hashing import Hash
from ..token import create_access_token

router = APIRouter(
    tags=["Authentication"]
)

@router.post("/login")
def login(request: Annotated[OAuth2PasswordRequestForm, Depends()], session: SessionDep):
    user = session.query(User).filter(User.email == request.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Invalid Credential.')

    if not Hash.verify_password(request.password, user.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Incorrect Password.')

    access_token = create_access_token(data={"sub": user.email})
    return Token(access_token=access_token, token_type="bearer")
