from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
from enum import StrEnum

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float
    is_offer:bool | None = None

class UserIn(BaseModel):
    username:str
    lastname:str
    email: EmailStr
    full_name: str | None = None

@app.get("/")
async def root():
    return {"m":"main root, try to go /user"}

@app.get("/user")
async def read_user_me():
    return {"message":"you're gae"}

@app.put("/user/create")
async def create_user(user: UserIn, isAuthorized: bool | None = None):
    print(user.model_dump())
    return {"message":"User has been created successfully!"}
