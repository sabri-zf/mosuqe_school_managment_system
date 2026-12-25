from pydantic import BaseModel

class StudentResponseDto(BaseModel):
    f_name:str
    l_name:str
    BOD:str
    educationLevel:str
    active:bool