from data.utilities.database import insertInTO,createTable,isTableExists,selectFrom,updateTo,deleteTo,joinTable
from data.utilities.readJsonData import getDatabasePath
import data.interfaces.repo as rep
from model.student import Student as s
from model.dataMapping.responseStudentDto import StudentResponseDto as responseStudent


class ClsStudent(rep.repository):
    
    def createAsync(self,data: dict):
        databaseName:str= getDatabasePath()
        if not isTableExists(databaseName,'students'):
            
            #set the colums required for a table
            colums:dict = {
                "id" : "integer primary key autoincrement",
                "personId":"integer references people(id)",
                'educationLevel': "text not null",
                'active': 'integer not null default 1'
            }
            createTable(databaseName,'students',colums)
        
        return insertInTO(databaseName,'students',data)
    
    def readAllAsync(self)-> tuple[s]:
        databaseName:str= getDatabasePath()
        selectedRows = selectFrom(databaseName,'students',())

        if selectedRows == () or selectedRows == None : return None
        
        listofStudnet:list[s] = []
        for row in selectedRows:    
                listofStudnet.append(s(personId=row[1],educationLevel=row[2],active=bool(row[3])))
            
        return tuple(listofStudnet)
    
    def findAsync(self,id:int)-> s | None:
        databaseName:str = getDatabasePath()
        selectedRow = selectFrom(databaseName,'students',(),f'id ={id}',1)
        
        if selectedRow == None : return None
        
        return s(personId=selectedRow[1],educationLevel=selectedRow[2],active=selectedRow[3])
    
    def updateAsync(self,id: int,data: dict):
        databaseName:str = getDatabasePath()
        return updateTo(databaseName,'students',data,f'id ={id}')

    def deleteAsync(self, id:int)-> bool:
        databaseName:str = getDatabasePath()
        return deleteTo(databaseName,'students',f'id ={id}')

    def readStudentInfoAsync(self)-> tuple:
        databaseName:str= getDatabasePath()
        
        operation = joinTable(databaseName,'students','people','inner',('educationLevel','active'),('f_name','l_name','BOD'),'t2.id = t1.personId')
        
        if operation is None : return None
        
        listofStudnet:list[responseStudent] = []
        for row in operation:    
                listofStudnet.append(responseStudent(educationLevel= row[0],active=bool(row[1]),f_name=row[2],l_name=row[3],BOD=row[4]))
            
        return tuple(listofStudnet)



