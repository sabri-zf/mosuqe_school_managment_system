from pydantic import BaseModel

class UserResponseDto(BaseModel):
    f_name:str
    l_name:str
    BOD:str
    username:str
    role:str
    active:bool