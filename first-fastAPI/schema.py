from pydantic import *

class UserCreate(BaseModel):
    name:str
    age:int

class UserResponse(BaseModel):
    id:int
    name:str
    age:int

class Config:
    orm_mode=True

class UserUpdate(BaseModel):
    name: str
    email: str