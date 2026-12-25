import data.interfaces.repo as rep
from data.utilities.database import insertInTO,createTable,isTableExists,selectFrom,updateTo,deleteTo
from data.utilities.readJsonData import getDatabasePath
from model.admin import Admin as A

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
    
       