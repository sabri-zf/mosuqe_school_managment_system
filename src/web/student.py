from fastapi import APIRouter,HTTPException,status
from model.student import Student as s
from services.student import Studnet as ss


router = APIRouter(prefix="/v1/students")

@router.get('/',status_code=status.HTTP_200_OK,tags=['Student'])
def getAllStudentAsync()-> tuple:
    listofStudent = ss().readAllAsync() 
    
    if listofStudent == None: raise HTTPException(status.HTTP_404_NOT_FOUND,{'details':"data not found"})
    
    return listofStudent

@router.get('/info',tags=['Student'],status_code=status.HTTP_200_OK)
def getAllStudentsInfo()->tuple:
    studentInfo = ss().readStudnetsInfoAsync()
    
    if studentInfo is None :
        raise HTTPException(status.HTTP_404_NOT_FOUND,{'details':"data not found"})
    
    return studentInfo

@router.get('/find',status_code=status.HTTP_200_OK,name="Find a studnet by id",tags=['Student'])
def findStudnetAsync(id: int):
    if id <=0 : 
        raise HTTPException(status.HTTP_400_BAD_REQUEST,'invalid id entered')
    
    result = ss().findAsync(id)
    
    if result == None: raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,{'details':"Error, failed operation :( "})

    return result

@router.post('/create',status_code= status.HTTP_201_CREATED,tags=['Student'])
def addNewStudnetAsync(studnetInfo:s)-> dict:
    """add new Studnet request"""
    if ss().createAsync(dict(studnetInfo)): return {"details":'studnet has been created'}

    raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,{'details':"Error, failed operation :( "})

@router.put('/update/{id}',status_code= status.HTTP_200_OK,tags=['Student'])
def updateEntierStudnetRecordAsync(id:int,studnetInfo: s)-> dict:
    if id <= 0 : 
            raise HTTPException(status.HTTP_400_BAD_REQUEST,f"the id {id} doesn't vaild")
        
    if ss().updateAsync(id,dict(studnetInfo)):
        return {'details':"update studnet's been done", 'data':studnetInfo}
    
    raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,{'details':"Error, failed operation :( "})

@router.delete('/remove/{id}',tags=['Student'])
def deleteStudnetAsync(id: int)-> dict:
    if id <= 0 : 
        raise HTTPException(status.HTTP_400_BAD_REQUEST,f"the id {id} doesn't vaild")
    
    if ss().deleteAsync(id):
        return {'details':"the studnet's deleted successfully"}
    
    raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR,{'details':"Error, failed operation :( "})
