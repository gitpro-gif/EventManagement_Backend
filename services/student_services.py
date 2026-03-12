from models.feedback import Student
from sqlalchemy.orm import Session
from schemas import StudentPost

def createStudent(db: Session, data: StudentPost):
    student_instance = Student(**data.model_dump())
    db.add(student_instance)
    db.commit()
    db.refresh(student_instance)
    return student_instance


def getStudents(db: Session):
    return db.query(Student).all()


def getStudentsById(id: int, db: Session):
    return db.query(Student).filter(Student.id == id).first()


def updateStudent(id: int, student: StudentPost, db: Session):
    findResult = db.query(Student).filter(Student.id == id).first()
    if findResult:
        for key, value in student.model_dump().items():
            setattr(findResult, key, value)
        db.commit()
        db.refresh(findResult)
    return findResult


def deleteStudent(id: int, db: Session):
    findResult = db.query(Student).filter(Student.id == id).first()
    if findResult:
        db.delete(findResult)
        db.commit()
    return findResult