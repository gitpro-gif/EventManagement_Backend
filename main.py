from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routing.student_routing import router
from routing.feedback_routing import feedrouter
from routing.event_routing import event_router
from db import create_db

app = FastAPI()

app.include_router(router)
app.include_router(feedrouter)
app.include_router(event_router)

create_db()

origins = [
    "http://localhost:5173",
    "http://localhost:3000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message" : "Fastapi is working"}