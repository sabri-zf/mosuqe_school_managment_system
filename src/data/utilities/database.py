import sqlite3 as sql
from os import path
from typing import Any

from io import StringIO as string

def __IsDataBaseExist(databaseName:str)-> bool:
    
    if databaseName == '' or databaseName == None : return False
    
    return path.exists(databaseName)

def _validationData(db: str,table: str)-> bool:
    return (db == '' or db == None) and (table == '' or table == None)

def columsHandler(data: dict):
    colums:str = ''
    for key in data:
        colums += key +','
    
    colums = colums.removesuffix(',')
    print(colums)
        
    return colums

def coulumnsJoinHandler(table1: tuple,table2: tuple)->str:
    
    # using the buffer stringIO in the memeory efficient better than standard str
    columns:string = string()
    
    for column in table1:
        columns.write(f't1.{column},')
    
    for column in table2:
        columns.write(f't2.{column},')
    
    result = columns.getvalue()
    result:str = result.removesuffix(",")
    columns.close()
    
    return result

def coulumnsJoin_3_Handler(table1: tuple,table2: tuple,table3: tuple)->str:
    
    # using the buffer stringIO in the memeory efficient better than standard str
    # is a built-in Python class that creates an in-memory text stream, allowing 
    # you to treat a regular string just like a file without reading from or writing to disk
    # String building. Efficiently assemble large strings from many small chunks in memory better than str data type
    
    columns:string = string()
    
    for column in table1:
        columns.write(f't1.{column},')
    
    for column in table2:
        columns.write(f't2.{column},')
        
    for column in table3:
        columns.write(f't3.{column},')
    
    result = columns.getvalue()
    result:str = result.removesuffix(",")
    columns.close()
    
    return result


def updateColumsHandler(data):
    
    colums:str = ''
    for datum in data:
        try:
            int(data[datum])
            colums += f"{datum}={data[datum]},"

        except ValueError:
            colums += f"{datum}='{data[datum]}',"
    
    colums = colums.removesuffix(',')
    
    return colums

def queryInsertBulider(table: str,data: dict,colums: str)-> str:
    
    # query = 'insert into Student (id,name,age) values ('
    
    query:str =f"insert into {table} ({colums}) values ("
        
    for key in data:
        if type(data[key]) == type(""):
            query += f"'{data[key]}',"
        else:
            query += f'{data[key]},'

        
    query = query.removesuffix(",")
        
    query+=')'
    
    return query

def querySelectBulider(tableName: str,selectedNumber: int,clause: str,colums: str)-> str:
    
    query = f'select '
    query += f'{colums} from {tableName} '
    
    if clause != '': query += f'where {clause} '
    if selectedNumber != 0 : query += f'limit {selectedNumber} '
    
    return query

def queryJoinBulider(tableName1: str,tableName2: str,joinType: str,colums:str,condition: str,selectedNumber: int = 0) -> str:

    query = f'select {colums} from {tableName1} as t1 '
    query += f'{joinType} join {tableName2} as t2 '
    query += f'on {condition} '

    if selectedNumber > 0:
        query += f'limit {selectedNumber} '

    return query


def queryJoin_3_Bulider(tableName1: str,tableName2: str,tableName3: str,joinType: str,colums:str,condition1: str,condition2: str,selectedNumber: int = 0) -> str:

    buffer:string = string()
    
    buffer.write(f'select {colums} from {tableName1} as t1 ')
    buffer.write(f'{joinType} join {tableName2} as t2 on {condition1}')
    buffer.write(f' {joinType} join {tableName3} as t3 on {condition2}')

    if selectedNumber > 0:
        buffer.write(f'limit {selectedNumber}')
    
    query:str = buffer.getvalue()
    
    buffer.close()

    return query


def queryUpdateBuilder(tableName:str,colums:str, filterType: str)-> str:
    
    return f'update {tableName} set {colums} where {filterType} '


########################## Database Core Operation ############################# 

### DML
def insertInTO(databaseName: str,tableName:str,data: dict)-> bool:
    
    try:
        conn = sql.Connection(databaseName)
        curr = conn.cursor()
        
        colums = columsHandler(data)
        query = queryInsertBulider(tableName,data,colums)
        
        curr.execute(query)
        
        return curr.rowcount > 0

    except sql.OperationalError:
        print("Error ouccurred on system")
    finally:
        conn.commit()
        conn.close()
    
    return False

def updateTo(databaseName:str,tableName: str,data: dict,whereCondition:str)-> bool:
    
    if _validationData(databaseName,tableName) : return False
    
    try:
        conn = sql.Connection(databaseName)
        curr = conn.cursor()
        
        colums:str = updateColumsHandler(data)
        query = queryUpdateBuilder(tableName,colums,whereCondition)
        
        print(query)
        curr.execute(query)
        
        return curr.rowcount > 0

    except sql.OperationalError:
        print('Erorr ouccurred on internal system update db')
    finally:
        conn.commit()
        conn.close
    
    return False

def deleteTo(databaseName:str,tableName: str,whereCondition: str)-> bool:
    
    if _validationData(databaseName,tableName) : return False

    try:
        conn = sql.Connection(databaseName)
        curr = conn.cursor()
        
        query:str = f'delete from {tableName} where {whereCondition}'

        curr.execute(query)
        
        return curr.rowcount > 0
    except sql.OperationalError:
        print('An error ouccrred on internal system deleted db')
    finally:
        conn.commit()
        conn.close()
    
    return False

## DQL

def joinTable(databaseName: str, tableName1: str, tableName2: str,joinType: str,elementTable1: tuple,elementsTable2: tuple,condition: str, selectedNumber: int = 0) -> tuple | None:

    try:
        conn = sql.Connection(databaseName)
        curr = conn.cursor()

        colums = coulumnsJoinHandler(elementTable1,elementsTable2) if len(elementTable1) > 0 else '*'

        query = queryJoinBulider(tableName1, tableName2, joinType,colums, condition, selectedNumber)

        print(query)
        curr.execute(query)
                
        conn.commit()

        if selectedNumber > 0:
            result = curr.fetchone()
            return None if result == None else result
        else:
            return tuple(curr.fetchall())

    except sql.OperationalError as ex:
        print(ex.args)
        print("Error occurred on system JoinTable")
        return None

    finally:
        conn.close()

    return ()

def join_3_Tables(databaseName: str, tableName1: str, tableName2: str,tableName3: str,joinType: str,elementsTable1: tuple,elementsTable2: tuple,elementsTable3: tuple, condition1: str,condition2: str, selectedNumber: int = 0) -> tuple | None:

    try:
        conn = sql.Connection(databaseName)
        curr = conn.cursor()

        colums = coulumnsJoin_3_Handler(elementsTable1,elementsTable2,elementsTable3) if len(elementsTable1) > 0 or len(elementsTable2) > 0 or len(elementsTable2) > 0 or len(elementsTable3)  else '*'

        query = queryJoin_3_Bulider(tableName1, tableName2,tableName3, joinType,colums, condition1,condition2, selectedNumber)

        print(query)
        curr.execute(query)
                
        conn.commit()

        if selectedNumber > 0:
            result = curr.fetchone()
            return None if result == None else result
        else:
            return tuple(curr.fetchall())

    except sql.OperationalError as ex:
        print(ex.args)
        print("Error occurred on system JoinTable")
        return None

    finally:
        conn.close()

    return ()

def selectFrom(databaseName: str,tableName: str,selectedElement: tuple,clause: str= '',selectedNumber: int=0)-> tuple:
    """ 
    this function responsible for select items from a spscific table

    Args:
        databaseName (str): database name
        tableName (str): table of selected items
        selectedElement (tuple): list of selected items
        clause (str, optional): the condition for filiter a table. Defaults to ''.
        selectedNumber (int, optional): specifie how much row do you want return. Defaults to 0.

    Returns:
        tuple: a list of row indiviual table data 
    """
    try:
        conn = sql.Connection(databaseName)
        
        curr= conn.cursor()
        
        colums = columsHandler(selectedElement) if len(selectedElement) > 0 else '*'
        query = querySelectBulider(tableName,selectedNumber,clause,colums)
        
        print(query)
        curr.execute(query)
        
        conn.commit()
        
        if selectedNumber > 0:
            result =curr.fetchone()
            return  None if result == None else result
        else:
            return tuple(curr.fetchall())
    
    except sql.OperationalError:
        print("error ouccurres on system selectFrom")
        return None   
    finally:
        conn.close()
    
    return ()

## DDL
def createTable(databaseName: str,tableName: str,colums: dict) -> bool:
    
    if _validationData(databaseName,tableName): return False
    
    try:
        conn = sql.Connection(databaseName)
        curr = conn.cursor()
        
        query:str = f'create table if not exists {tableName}('
        
        for key in colums:
            query+= f'{key} {colums[key]},'
        
        query = query.removesuffix(',')
        query += ') strict;'
        
        curr.execute(query)
        conn.commit()
        
        return curr.rowcount
    except sql.OperationalError:
        print('Erorr ouccurred on the operation for crate a table')
    finally:
        conn.close()
    
    return False

def isTableExists(databaseName: str,tableName: str)-> bool:
    
    if _validationData(databaseName,tableName): return False
    
    try:
        conn = sql.Connection(databaseName)
        curr = conn.cursor()
        
        query:str = f"""SELECT EXISTS (
                        SELECT 1 
                        FROM sqlite_master 
                        WHERE type = 'table' 
                        AND name = '{tableName}' COLLATE NOCASE
                        );
        """
        curr.execute(query)
        
        bool(curr.fetchone())
        return bool(curr.fetchone())
    except sql.OperationalError:
        print("Erorr ouccurred on check exists table")
    finally:
        conn.commit()
        conn.close()
    
    return False