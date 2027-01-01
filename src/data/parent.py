import data.interfaces.repo as rep
from data.utilities.database import insertInTO,createTable,isTableExists,selectFrom,updateTo,deleteTo,joinTable
from data.utilities.readJsonData import getDatabasePath
from model.parent import Parent as p
from model.dataMapping.responseParentDto import ParentResponseDto as ParentDto
class clsParent(rep.repository):

    
    def createAsync(self,data: dict):
        databaseName:str= getDatabasePath()
        if not isTableExists(databaseName,'parents'):
            
            #set the colums required for a table
            colums:dict = {
                "id" : "integer primary key autoincrement",
                "personId":"integer references people(id)",
            }
            createTable(databaseName,'parents',colums)
        
        return insertInTO(databaseName,'parents',data)

    def readAllAsync(self)-> tuple[p]:
        databaseName:str= getDatabasePath()
        selectedRows = selectFrom(databaseName,'parents',())
    
        if selectedRows == () or selectedRows == None : return None
        
        listofParent:list[p] = []
        for row in selectedRows:    
                listofParent.append(p(personId=row[1]))
            
        return listofParent

    def findAsync(self,id:int):
        databaseName:str = getDatabasePath()
        selectedRow = selectFrom(databaseName,'parents',(),f'id ={id}',1)
                
        if selectedRow == None : return None

        return p(personId=selectedRow[1])

    def updateAsync(self,id: int,data:dict):
        databaseName:str = getDatabasePath()
        return updateTo(databaseName,'parents',data,f'id ={id}')

    def deleteAsync(self, id:int)-> bool:
       databaseName:str = getDatabasePath()
       return deleteTo(databaseName,'parents',f'id ={id}')

    def readParentInfoAsync(self)-> tuple:
        databaseName:str= getDatabasePath()
        
        operation = joinTable(databaseName,'parent','people','inner',('',),('f_name','l_name','BOD'),'t2.id = t1.personId')
        
        if operation is None : return None
        
        listofStudnet:list[ParentDto] = []
        for row in operation:    
                listofStudnet.append(ParentDto(f_name=row[0],l_name=row[1],BOD=row[2]))
            
        return tuple(listofStudnet)   