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

@app.get("/auth")
async def auth():
    return {"message":"authenticaion"}

@app.get("/data/{$item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q":q}

@app.put("/item/{item_id}")
async def read_item(item_id:int, item: Item):
    return {"item_name":item.name, "item_id":item_id, "item price:":item.price}
