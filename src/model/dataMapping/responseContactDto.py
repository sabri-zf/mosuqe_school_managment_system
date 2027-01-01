from pydantic import BaseModel

class ContactResponseDto(BaseModel):
    f_name:str
    l_name:str
    BOD:str
    email:str
    phoneNumber:str
    address:str