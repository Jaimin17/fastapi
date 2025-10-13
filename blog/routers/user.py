from ..schemas import ShowUser, Users
from ..database import SessionDep
from ..repository import user
from fastapi import APIRouter

router = APIRouter(
    prefix="/user",
    tags=["Users"]
)

@router.post("/", response_model=ShowUser)
def create_user(request: Users, session: SessionDep):
    return user.create_user(request, session)

@router.get("/{id}", response_model=ShowUser)
def show_user_by_id(id: str, session: SessionDep):
    return user.show_user_by_id(id, session)