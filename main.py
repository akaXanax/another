from fastapi import FastAPI, Query
from pydantic import BaseModel, EmailStr
from enum import StrEnum

app = FastAPI()

class ModelName(StrEnum):
    one="one"
    two="two"
    three="three"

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

@app.get("/foo/{q}")
async def foo(q:Annotated[str | None, Query(max_length=50)] = None):
    if q:
        return q
    return {"m": "oops"}

@app.put("/user/create")
async def create_user(user: UserIn, isAuthorized: bool | None = None):
    print(user.model_dump())
    return {"message":"User has been created successfully!"}

@app.get("/fooo/{model_name}")
async def get_model(model_name: ModelName):
    if model_name is ModelName.one:
        return {"modelname":model_name, "m":"one"}
    
    if model_name is ModelName.two:
        return {"modelname":model_name, "m":"two"}

    return {"modelname":model_name, "m":"three"}
    

