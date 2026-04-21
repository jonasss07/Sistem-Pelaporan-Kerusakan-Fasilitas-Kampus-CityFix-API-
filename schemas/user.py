from pydantic import BaseModel

class UserBase(BaseModel):
    nama: str
    nim: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True
