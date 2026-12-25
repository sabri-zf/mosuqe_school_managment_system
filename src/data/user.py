import data.interfaces.repo as rep
from data.utilities.database import insertInTO,createTable,isTableExists,selectFrom,updateTo,deleteTo
from data.utilities.readJsonData import getDatabasePath
from model.user import User as u

class clsUser(rep.repository):

    def createAsync(self,data: dict):
        databaseName:str= getDatabasePath()
        if not isTableExists(databaseName,'users'):
            
            #set the colums required for a table
            colums:dict = {
                "id" : "integer primary key autoincrement",
                "personId":"integer references people(id)",
                'username': "text null",
                'password': 'text null',
                'role': 'text not null',
                'active': 'integer not null default 1'
            }
            createTable(databaseName,'users',colums)
        
        return insertInTO(databaseName,'users',data)

    def readAllAsync(self)-> tuple:
        databaseName:str= getDatabasePath()
        selectedRows = selectFrom(databaseName,'users',())
    
        if selectedRows == () or selectedRows == None : return None
        
        listofUser:list = []
        for row in selectedRows:    
                listofUser.append(u(personId=row[1],username=row[2],password=row[3],role=row[4],active=bool(row[5])))
            
        return listofUser

    def findAsync(self,id:int):
        databaseName:str = getDatabasePath()
        selectedRow = selectFrom(databaseName,'users',(),f'id ={id}',1)
                
        if selectedRow == None : return None

        return u(personId=selectedRow[1],username=selectedRow[2],password=selectedRow[3],Role=selectedRow[4],active=selectedRow[5])

    def updateAsync(self,id: int,data:dict):
        databaseName:str = getDatabasePath()
        return updateTo(databaseName,'users',data,f'id ={id}')

    def deleteAsync(self, id:int)-> bool:
       databaseName:str = getDatabasePath()
       return deleteTo(databaseName,'users',f'id ={id}')
       