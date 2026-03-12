from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import get_db
import services.event_services, schemas

event_router = APIRouter(
    prefix="/event",
    tags=["Event API's"]
)

@event_router.post("/", response_model=schemas.EventResponse)
async def eventPost(event: schemas.EventPost, db: Session = Depends(get_db)):
    return services.event_services.createEvent(event, db)


@event_router.get("/", response_model=list[schemas.EventResponse])
async def eventGet(db: Session = Depends(get_db)):
    return services.event_services.getAllEvents(db)


@event_router.get("/filter/{id}", response_model=schemas.EventResponse)
async def eventGetById(id: int, db: Session = Depends(get_db)):
    result = services.event_services.getEventById(id, db)
    if result:
        return result
    raise HTTPException(status_code=404, detail="Event Id not found")


@event_router.put("/up/{id}", response_model=schemas.EventResponse)
async def eventUpdate(id: int, data: schemas.EventPost, db: Session = Depends(get_db)):
    updateEvent = services.event_services.updateEvent(id, data, db)
    if not updateEvent:
        raise HTTPException(status_code=404, detail="No Event Id found")
    return updateEvent


@event_router.delete("/del/{id}", response_model=schemas.EventResponse)
async def deleteEvent(id: int, db: Session = Depends(get_db)):
    delEvent = services.event_services.deleteEvent(id, db)
    if not delEvent:
        raise HTTPException(status_code=404, detail="No Event Id Found")
    return delEvent