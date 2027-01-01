import data.interfaces.repo as rep
from data.utilities.database import insertInTO,createTable,isTableExists,selectFrom,updateTo,deleteTo,joinTable
from data.utilities.readJsonData import getDatabasePath
from model.contact import Contact as c
from model.dataMapping.responseContactDto import ContactResponseDto as ContactDto
class clsContact(rep.repository):

    
    def createAsync(self,data: dict):
        databaseName:str= getDatabasePath()
        if not isTableExists(databaseName,'contact'):
            
            #set the colums required for a table
            colums:dict = {
                "id" : "integer primary key autoincrement",
                "personId":"integer references people(id)",
                'email': "text not null",
                'phoneNumber': 'text not null',
                'address': 'text not null',
            }
            createTable(databaseName,'contact',colums)
        
        return insertInTO(databaseName,'contact',data)

    def readAllAsync(self)-> tuple[c]:
        databaseName:str= getDatabasePath()
        selectedRows = selectFrom(databaseName,'contact',())
    
        if selectedRows == () or selectedRows == None : return None
        
        listofContact:list[c] = []
        for row in selectedRows:    
                listofContact.append(c(personId=row[1],email=row[2],phoneNumber=row[3],address=row[4]))
            
        return tuple(listofContact)

    def findAsync(self,id:int):
        databaseName:str = getDatabasePath()
        selectedRow = selectFrom(databaseName,'contact',(),f'id ={id}',1)
                
        if selectedRow == None or selectedRow == () :
            return None
        
        print(selectedRow)
        return c(personId=selectedRow[1],email=selectedRow[2],phoneNumber=selectedRow[3],address=selectedRow[4])

    def updateAsync(self,id: int,data:dict):
        databaseName:str = getDatabasePath()
        return updateTo(databaseName,'contact',data,f'id ={id}')

    def deleteAsync(self, id:int)-> bool:
       databaseName:str = getDatabasePath()
       return deleteTo(databaseName,'contact',f'id ={id}')
    
    def readContactInfoAsync(self)-> tuple:
        databaseName:str= getDatabasePath()
        
        operation = joinTable(databaseName,'contact','people','inner',('email','phoneNumber','address'),('f_name','l_name','BOD'),'t2.id = t1.personId')
        
        if operation is None : return None
        
        listofStudnet:list[ContactDto] = []
        for row in operation:    
                listofStudnet.append(ContactDto(educationLevel= row[0],active=bool(row[1]),f_name=row[2],l_name=row[3],BOD=row[4]))
            
        return tuple(listofStudnet)   