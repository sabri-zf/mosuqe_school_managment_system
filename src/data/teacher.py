import data.interfaces.repo as rep
from data.utilities.database import insertInTO,createTable,isTableExists,selectFrom,updateTo,deleteTo,join_3_Tables
from data.utilities.readJsonData import getDatabasePath
from model.teacher import  Teacher as t
from model.dataMapping.responseTeacherDto import TeacherResponseDto as teacherDto

class clsTecher(rep.repository):

    def createAsync(self,data: dict):
        databaseName:str= getDatabasePath()
        if not isTableExists(databaseName,'teachers'):
            
            #set the colums required for a table
            colums:dict = {
                "id" : "integer primary key autoincrement",
                "userId":"integer references Users(id)",
                'educationLevel': "text not null",
                'rank': 'text not null'
            }
            createTable(databaseName,'teachers',colums)
        
        return insertInTO(databaseName,'teachers',data)

    def readAllAsync(self)-> tuple[t]:
        databaseName:str= getDatabasePath()
        selectedRows = selectFrom(databaseName,'teachers',())
    
        if selectedRows == () or selectedRows == None : return None
        
        lisofTecher:list[t] = []
        for row in selectedRows:    
                lisofTecher.append(t(userId=row[1],educationLevel=row[2],rank=row[3]))
            
        return lisofTecher

    def findAsync(self,id:int):
        databaseName:str = getDatabasePath()
        selectedRow = selectFrom(databaseName,'teachers',(),f'id ={id}',1)
                
        if selectedRow == None : return None

        return t(userId=selectedRow[1],educationLevel=selectedRow[2],rank=selectedRow[3])

    def updateAsync(self,id: int,data:dict):
        databaseName:str = getDatabasePath()
        return updateTo(databaseName,'teachers',data,f'id ={id}')

    def deleteAsync(self, id:int)-> bool:
        databaseName:str = getDatabasePath()
        return deleteTo(databaseName,'teachers',f'id ={id}')

    def readTeachersInfoAsync(self):
        databaseName:str= getDatabasePath()
                
        operation = join_3_Tables(databaseName,'users','people','teachers','inner',('username','role','active'),('f_name','l_name','BOD'),('educationLevel','rank'),'t2.id = t1.personId','t1.id = t3.userId')
        
        if operation is None : return None
        
        listofStudnet:list[teacherDto] = []
        for row in operation:    
                listofStudnet.append(teacherDto(username= row[0],role=row[1],active=row[2],f_name=row[3],l_name=row[4],BOD=row[4],educationLevel=row[5],rank=row[6]))
            
        return tuple(listofStudnet)