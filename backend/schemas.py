from pydantic import BaseModel

class UserCreate(BaseModel):
    id : int
    first_name : str
    last_name : str
    email : str
    age : int
    address : str
    color : str


class UserUpdateAddress(BaseModel):
    address : str


class UserUpdate(BaseModel):
    first_name : str
    last_name : str
    email : str
    age : int
    address : str
    color : str
