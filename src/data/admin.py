import data.interfaces.repo as rep
from data.utilities.database import insertInTO,createTable,isTableExists,selectFrom,updateTo,deleteTo,join_3_Tables
from data.utilities.readJsonData import getDatabasePath
from model.admin import Admin as A
from model.dataMapping.responseAdminDto import AdminResponseDto as AdminDto
class clsAdmin(rep.repository):

    def createAsync(self,data: dict):
        databaseName:str= getDatabasePath()
        if not isTableExists(databaseName,'admin'):
            
            #set the colums required for a table
            colums:dict = {
                "id" : "integer primary key autoincrement",
                "userID":"integer references Users(id)",
                'educationLevel': "text not null",
            }
            createTable(databaseName,'admin',colums)
        
        return insertInTO(databaseName,'admin',data)

    def readAllAsync(self)-> tuple[A]:
        databaseName:str= getDatabasePath()
        selectedRows = selectFrom(databaseName,'admin',())
    
        if selectedRows == () or selectedRows == None : return None
        
        listofAdmin:list[A] = []
        for row in selectedRows:    
                listofAdmin.append(A(userID=row[1],educationLevel=row[2]))
            
        return listofAdmin

    def findAsync(self,id:int):
        databaseName:str = getDatabasePath()
        selectedRow = selectFrom(databaseName,'admin',(),f'id ={id}',1)
                
        if selectedRow == None : return None

        return A(userID=selectedRow[1],educationLevel=selectedRow[2])

    def updateAsync(self,id: int,data:dict):
        databaseName:str = getDatabasePath()
        return updateTo(databaseName,'admin',data,f'id ={id}')

    def deleteAsync(self, id:int)-> bool:
       databaseName:str = getDatabasePath()
       return deleteTo(databaseName,'admin',f'id ={id}')
    
    def readAdminInfoAsync(self):
       databaseName:str= getDatabasePath()
               
       operation = join_3_Tables(databaseName,'admin','people','users','inner',('educationLevel',),('f_name','l_name','BOD'),('username','role','active'),'t2.id = t1.personId','t3.id = t1.userId')
       
       if operation is None : return None
       
       listofStudnet:list[AdminDto] = []
       for row in operation:    
               listofStudnet.append(AdminDto(username= row[0],role=row[1],active=row[2],f_name=row[3],l_name=row[4],BOD=row[4],educationLevel=row[5]))
           
       return tuple(listofStudnet)   