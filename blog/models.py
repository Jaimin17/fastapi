import uuid
from typing import Optional

from sqlmodel import Field, Relationship, SQLModel, Relationship

class Blog(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    title: str = Field(nullable=False)
    body: str = Field(nullable=False)
    user_id: uuid.UUID = Field(default=None, foreign_key="user.id")

    creator: Optional["User"] = Relationship(back_populates="blogs")

    model_config = {
        "arbitrary_types_allowed": True,
        "from_attributes": True,
    }

class User(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    name: str = Field(nullable=False)
    email: str = Field(nullable=False)
    password: str = Field(nullable=False)


    blogs: list["Blog"] = Relationship(back_populates="creator")

    model_config = {
        "arbitrary_types_allowed": True,
        "from_attributes": True,
    }