
from data.teacher import clsTecher as cls
import data.interfaces.repo as rep


class Teacher(rep.repository):
    
    def createAsync(self,data: dict):
        return  cls().createAsync(data)
    
    def readAllAsync(self):
        return  cls().readAllAsync()
    
    def findAsync(self,id:int):
        if id <= 0 : return None
        return cls().findAsync(id)

    def updateAsync(self,id:int,data:dict):
        return cls().updateAsync(id,data)
    
    def deleteAsync(self,id:int):
        if id <= 0 : return False
        return  cls().deleteAsync(id)

    def readteachersInfoAsync(self):
        return cls().readTeachersInfoAsync()

