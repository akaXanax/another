from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder

app = FastAPI()
data = {}

class Item(BaseModel):
    name: str
    price: float
    is_offer:bool | None = None

@app.get("/")
async def root():
    data = {"message":"zasohshaya sperma"}
    json_data = jsonable_encoder(data)
    return JSONResponse(content=json_data)

@app.get("/user/me")
async def read_user_me():
    return {"message":"you're gae"}

@auth.get("/user/{user_id}")
async def get_user_id(user_id: str):
    return {"message":"userid is ${user_id}"}
