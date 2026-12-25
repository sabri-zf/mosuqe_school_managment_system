from pydantic import BaseModel

class User(BaseModel):
    personId:int
    username:str
    password:str
    role:str
    active:bool