from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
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
    data = {"message":"zasohshaya sperma"}
    json_data = jsonable_encoder(data)
    return JSONResponse(content=json_data)

@app.get("/user")
async def read_user_me():
    return {"message":"you're gae"}

@app.post("/user/create")
async def create_user(user: UserIn) -> UserIn:
    print(user)
    return {"message":"User has been created successfully!"}
