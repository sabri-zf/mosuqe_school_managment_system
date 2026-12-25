from pydantic import BaseModel

class TeacherResponseDto(BaseModel):
    f_name:str
    l_name:str
    BOD:str
    username:str
    role:str
    active:bool
    educationLevel:str
    rank:str