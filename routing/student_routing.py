from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import get_db
import services.student_services, schemas

router = APIRouter(
    prefix="/student",
    tags=["Student API's"]
)

@router.post("/", response_model=schemas.StudentResponse)
async def studentPost(student : schemas.StudentPost ,db : Session = Depends(get_db)):
    return services.student_services.createStudent(db, student)

@router.get("/", response_model=list[schemas.StudentResponse])
async def studentGet(db: Session = Depends(get_db)):
    return services.student_services.getStudents(db)

@router.get("/filter/{id}", response_model=schemas.StudentResponse)
async def studentGetById(id: int, db: Session = Depends(get_db)):
    result = services.student_services.getStudentsById(id, db)
    if result:
        return result
    raise HTTPException(status_code=404, detail="Id not found")

@router.put("/up/{id}", response_model=schemas.StudentResponse)
async def studentUpdate(id: int, data : schemas.StudentPost, db: Session = Depends(get_db)):
    updateStudent = services.student_services.updateStudent(id, data, db)
    if not updateStudent:
        raise HTTPException(status_code=404, detail="No Id found")
    return updateStudent

@router.delete("/del/{id}", response_model=schemas.StudentResponse)
async def deleteStudent(id: int, db: Session = Depends(get_db)):
    delStudent = services.student_services.deleteStudent(id, db)
    if not delStudent:
        raise HTTPException(status_code=404, detail="No Id Found")
    return delStudent
    
