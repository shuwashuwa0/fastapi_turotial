from sqlmodel import SQLModel, Field

class User(SQLModel, table=True):
    __tablename__ = "users"

    id: int | None = Field(default=None, primary_key=True)
    name: str
    email: str
    password: str

class UserUpdate(SQLModel):
    name: str | None = None
    email: str | None = None
    password: str | None = None
