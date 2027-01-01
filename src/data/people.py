import data.interfaces.repo as rep
from model.person import Person as p
from data.utilities.database import createTable, isTableExists,insertInTO,selectFrom,updateTo,deleteTo
from data.utilities.readJsonData import getDatabasePath


class ClsPeople(rep.repository):
    
    def createAsync(self,data: dict)-> bool:
        
        databaseName:str = getDatabasePath() 
        print("=====>" ,databaseName)
        if not  isTableExists(databaseName,'people'):
            
            colums:dict = {
                'id': 'INTEGER primary key autoincrement',
                'f_name': 'TEXT not null',
                'l_name' : 'TEXT not null',
                'BOD' : 'TEXT not null'
            }
            
            createTable(databaseName,'people',colums)
        
        return   insertInTO(databaseName,'people',data)

    def readAllAsync(self)-> tuple[p]:
        databaseName:str = getDatabasePath()
        selectedRows = selectFrom(databaseName,'people',())
        
        listofPerson:list[p] = []
        for row in selectedRows:    
            listofPerson.append(p(f_name=row[1],l_name=row[2],BOD=row[3]))
        
        return listofPerson

    
    def findAsync(self,id:int):
        databaseName:str = getDatabasePath()
        result =  selectFrom(databaseName,'people',(),'id ='+str(id),1)
        
        print(result)
        if result == None : return None
        
        return p(f_name= result[1],l_name=result[2],BOD= result[3])

    def updateAsync(self,id: int,data:p):
        databaseName:str = getDatabasePath()
        return updateTo(databaseName,'people',data,f'id = {id}')

    def deleteAsync(self, id:int)-> bool:
        databaseName:str = getDatabasePath()
        return deleteTo(databaseName,'people',f'id ={id}')
    