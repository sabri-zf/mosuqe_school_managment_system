
from pydantic import BaseModel

class StudentRequestDto(BaseModel):
    id:int
    F_name:str
    L_name:str
    BOD:str
    EducationLevel:str
    active:bool