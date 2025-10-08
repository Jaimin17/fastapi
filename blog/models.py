import uuid
from sqlmodel import Field, Relationship, SQLModel

class Blog(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    title: str = Field(nullable=False)
    body: str = Field(nullable=False)