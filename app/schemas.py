from pydantic import BaseModel, EmailStr
from typing import Optional

# =====================
# User Schemas
# =====================
class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int

    class Config:
        from_attributes = True   # replaces orm_mode in Pydantic v2


# =====================
# Token Schemas
# =====================
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None


# =====================
# Notes Schemas
# =====================
class NoteBase(BaseModel):
    title: str
    content: str
    tags: Optional[str] = None

class NoteCreate(NoteBase):
    pass

class Note(NoteBase):
    id: int
    owner_id: int

    class Config:
        from_attributes = True
