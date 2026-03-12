from models.feedback import Event
from sqlalchemy.orm import Session
from fastapi import Depends
import schemas

def createEvent(data: schemas.EventPost, db: Session):
    postevent = Event(**data.model_dump())
    db.add(postevent)
    db.commit()
    db.refresh(postevent)
    return postevent

def getAllEvents(db: Session):
    return db.query(Event).all()

def getEventById(id: int, db: Session):
    return db.query(Event).filter(Event.id == id).first()

def updateEvent(id : int, event: schemas.EventPost, db:Session):
    findResult = db.query(Event).filter(Event.id == id).first()
    if findResult:
        for key, value in event.model_dump().items():
            setattr(findResult, key, value)
        db.commit()
        db.refresh(findResult)
    return findResult

def deleteEvent(id: int, db: Session):
    findResult = db.query(Event).filter(Event.id == id).first()
    if findResult:
        db.delete(findResult)
        db.commit()
    return findResult