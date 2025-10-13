from typing import Annotated
from collections.abc import Generator
from fastapi.params import Depends
from sqlmodel import Session, create_engine, select

from .config import Settings
from .models import Blog
from sqlmodel import SQLModel

settings = Settings()

engine = create_engine(str(settings.SQLALCHEMY_DATABASE_URI), echo=True)

def init_db(session: Session) -> None:
    SQLModel.metadata.create_all(bind=engine)


def get_db() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_db)]