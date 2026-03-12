from pydantic import BaseModel, Field, EmailStr
from typing import Optional

class StudentCreate(BaseModel):
    name : str = Field(..., min_length= 5, max_length=20)
    email : EmailStr
    department : Optional[str] = None
    
class FeedbackCreate(BaseModel):
    course_name : str | None = None
    rating : int = Field(..., ge=1, le=5)
    comment : str | None = None
    student_id: int
    
class EventCreate(BaseModel):
    event_name : str = Field(..., min_length= 5, max_length=30)
    description : str | None = None
    date : str | None = None
    location : str | None = None

class StudentPost(StudentCreate):
    pass 

class StudentResponse(StudentCreate):
    id : int
    
    class Config:
        from_attributes = True
        
class FeedBackPost(FeedbackCreate):
    pass 

class FeedbackResponse(FeedbackCreate):
    id: int
    
    class Config:
        from_attributes = True
        
class EventPost(EventCreate):
    pass 

class EventResponse(EventCreate):
    id : int
    
    class Config:
        from_attributes = True