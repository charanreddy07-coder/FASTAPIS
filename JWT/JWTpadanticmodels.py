from pydantic import BaseModel,EmailStr


# When we create new user

class CreateUser(BaseModel):
    name:str
    email:EmailStr
    passord:str
    role:str


# to login alredy existing user

class LoginUser(BaseModel):
    email:EmailStr
    passord:str

