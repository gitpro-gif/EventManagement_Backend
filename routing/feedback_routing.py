from fastapi import APIRouter, Depends, HTTPException
import schemas, models, services.feedback_services
from db import get_db
from sqlalchemy.orm import Session

feedrouter = APIRouter(
    prefix="/feed",
    tags=["Feedback API's"]
)

@feedrouter.post("/", response_model=schemas.FeedbackResponse)
async def postFeedback(data: schemas.FeedBackPost, db: Session = Depends(get_db)):
    return services.feedback_services.createFeedback(data, db)

@feedrouter.get("/", response_model=list[schemas.FeedbackResponse])
async def getAllFeedback(db: Session = Depends(get_db)):
    return services.feedback_services.getAllFeedBack(db)

@feedrouter.get("/byid/{id}", response_model=schemas.FeedbackResponse)
async def getFeedbackById(id : int, db: Session = Depends(get_db)):
    result = services.feedback_services.getFeedbackById(id, db)
    if result:
        return result
    raise HTTPException(status_code=404, detail="Id not found")
    
@feedrouter.put("/up/{id}", response_model=schemas.FeedbackResponse)
async def UpdateFeedBack(id: int, data: schemas.FeedBackPost, db: Session = Depends(get_db)):
    result = services.feedback_services.updateFeedback(id, data, db)
    if result:
        return result
    raise HTTPException(status_code=404, detail="Id not found")


@feedrouter.delete("/del/{id}", response_model=schemas.FeedbackResponse)
async def deleteFeedback(id: int, db: Session = Depends(get_db)):
    del_feed = services.feedback_services.deleteFeedback(id, db)
    if not del_feed:
        raise HTTPException(status_code=404, detail="No Id Found")
    return del_feed