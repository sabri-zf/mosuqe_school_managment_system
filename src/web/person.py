
from fastapi import APIRouter,HTTPException,status
from fastapi.encoders import jsonable_encoder 
from services.person import Pesron as p
from model.person import Person

router = APIRouter(prefix='/v1/people')

@router.get('/',status_code= status.HTTP_200_OK,tags=['People'])
def getPeopleAsync():
    result =  p().readAllAsync()
    
    if result is None : 
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,"Erro occurred on system")
    
    return result

@router.post('/add',status_code= status.HTTP_201_CREATED,tags=['People'])
def createNewPersonAsync(personInfo: Person):
    result = p().createAsync(dict(personInfo))

    if not result:
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,"Erro occurred on system")
    
    return {'details':"add a new person has been done successfully"} 

@router.get('/find/{id}',tags=['People'],status_code= status.HTTP_200_OK,response_model= Person)
def findPersonAsync(id:int):
    if id <= 0:
            return HTTPException(status.HTTP_400_BAD_REQUEST,"bad request data invalid")
        
    result = p().findAsync(id)
    
    if result is None :
        raise HTTPException(status.HTTP_404_NOT_FOUND,"Data not found")
    
    return result

@router.put('/update/{id}',tags=['People'],status_code= status.HTTP_200_OK)
def updatePersonAsync(id: int,data: Person):
    
    if id <= 0:
        raise HTTPException(400,"bad request data invalid")
    
    jsonData = jsonable_encoder(data)
    
    if p().updateAsync(id,jsonData):
        return {'details':"update operation has been done"}
    
    raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,"Error occurred interal system")

@router.delete('/delete/{id}',tags=['People'],status_code=status.HTTP_200_OK)
def deletePersonAsync(id: int):
    if id <= 0:
            raise HTTPException(status.HTTP_400_BAD_REQUEST,"bad request data invalid")
    
    result = p().deleteAsync(id)
    
    if result:
        return {'details':'delete person has been done successfully'} 
        
    raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,"Error occurred intenral system")
