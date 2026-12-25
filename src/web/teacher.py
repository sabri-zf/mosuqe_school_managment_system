from fastapi import APIRouter, HTTPException, status

from services.teacher import Teacher as cls
from model.teacher import Teacher as teacher_model


router = APIRouter(prefix='/v1/teachers')


@router.get(
    '/',
    status_code=status.HTTP_200_OK,
    name='Retrieve all teachers',
    tags=['Teacher']
)
def getAllTeachersAsync():

    result = cls().readAllAsync()

    if result is None:
        raise HTTPException(
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            "An internal server error occurred"
        )

    return result


@router.get('/info',tags=['Teacher'],status_code=status.HTTP_200_OK)
def getAllTeachersInfo():
    teachersInfo = cls().readteachersInfoAsync()
        
    if teachersInfo is None :
        raise HTTPException(status.HTTP_404_NOT_FOUND,{'details':"data not found"})
    
    return teachersInfo


@router.post(
    '/create',
    status_code=status.HTTP_201_CREATED,
    name='Create a new teacher',
    tags=['Teacher']
)
def createTeacherAsync(teacherInfo: teacher_model):

    result = cls().createAsync(dict(teacherInfo))

    if not result:
        raise HTTPException(
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            "An internal server error occurred"
        )

    return {
        "details": "The teacher has been created successfully"
    }


@router.put(
    '/update/{id}',
    status_code=status.HTTP_200_OK,
    name='Update an existing teacher',
    tags=['Teacher']
)
def updateTeacherAsync(id: int, teacherInfo: teacher_model):

    if id <= 0:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"The teacher ID {id} is invalid"
        )

    result = cls().updateAsync(id, dict(teacherInfo))

    if not result:
        raise HTTPException(
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            "An internal server error occurred"
        )

    return {
        "details": "The teacher has been updated successfully"
    }


@router.get(
    '/find/{id}',
    status_code=status.HTTP_200_OK,
    name='Find an existing teacher',
    summary='Find Teacher',
    tags=['Teacher']
)
def findTeacherAsync(id: int):

    if id <= 0:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"The teacher ID {id} is invalid"
        )

    result = cls().findAsync(id)

    if result is None:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND,
            f"No teacher was found with ID {id}"
        )

    return result


@router.delete(
    '/remove/{id}',
    status_code=status.HTTP_200_OK,
    name='Delete an existing teacher',
    tags=['Teacher']
)
def deleteTeacherAsync(id: int):

    if id <= 0:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"The teacher ID {id} is invalid"
        )

    result = cls().deleteAsync(id)

    if not result:
        raise HTTPException(
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            "An internal server error occurred"
        )

    return {
        "details": "The teacher has been deleted successfully"
    }
