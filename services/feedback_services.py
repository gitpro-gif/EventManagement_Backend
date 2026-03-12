from models.feedback import Feedback
from sqlalchemy.orm import Session
from fastapi import Depends
import schemas, models
from db import get_db

def createFeedback(data: schemas.FeedBackPost, db: Session = Depends(get_db)):
    postFeedback = Feedback(**data.model_dump())
    db.add(postFeedback)
    db.commit()
    db.refresh(postFeedback)
    return postFeedback

def getAllFeedBack(db: Session):
    return db.query(Feedback).all()

def getFeedbackById(id: int, db: Session):
    return db.query(Feedback).filter(Feedback.student_id == id).first()

def updateFeedback(id: int, data: schemas.FeedBackPost, db : Session):
    result = db.query(Feedback).filter(Feedback.student_id == id).first()
    if result:
        for key, value in data.model_dump(exclude_none=True).items():
            setattr(result, key, value)
        db.commit()
        db.refresh(result)
    return result

def deleteFeedback(id: int, db: Session):
    find_feed = db.query(Feedback).filter(Feedback.student_id == id).first()
    if find_feed:
        db.delete(find_feed)
        db.commit()
    return find_feed