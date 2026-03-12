from db import Base
from sqlalchemy import Integer, Column, String, ForeignKey
from sqlalchemy.orm import relationship

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    email = Column(String, unique=True, nullable=False, index=True)
    department = Column(String, nullable=False)

    feedbacks = relationship("Feedback", back_populates="student", passive_deletes=True)
    
    
class Feedback(Base):
    __tablename__ = "feedback"

    id = Column(Integer, primary_key=True, index=True)
    course_name = Column(String, nullable=False, index=True)
    rating = Column(Integer, nullable=False)
    comment = Column(String)

    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"), nullable=False)
    student = relationship("Student", back_populates="feedbacks")
    

class Event(Base):
    __tablename__ = "events"
    
    id = Column(Integer, primary_key=True, index=True)
    event_name = Column(String, nullable=False, index=True)
    description = Column(String)
    date = Column(String)
    location = Column(String)