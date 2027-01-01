from pydantic import BaseModel

class ParentResponseDto(BaseModel):
    f_name:str
    l_name:str
    BOD:str
  