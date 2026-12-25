import data.interfaces.repo as rep
from data.student import ClsStudent as cls
from model.student import Student as s

class Studnet(rep.repository):
    
    def createAsync(self,data: dict):
        return cls().createAsync(data)
        
    def readAllAsync(self)-> tuple[s]:
        return cls().readAllAsync()
    
    
    def findAsync(self,id:int)-> s | None:
        if id <= 0 : return None
        return cls().findAsync(id)
    
    def updateAsync(self,id: int,data: dict):
        if id <= 0 : return None
        return cls().updateAsync(id,data)

    def deleteAsync(self,id: int):
        if id <= 0 : return None
        return  cls().deleteAsync(id)

    def readStudnetsInfoAsync(self)-> tuple:
        
        return cls().readStudentInfoAsync()