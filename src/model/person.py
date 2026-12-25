from pydantic import Field,BaseModel

class Person(BaseModel):
    f_name:str 
    l_name:str
    BOD:str