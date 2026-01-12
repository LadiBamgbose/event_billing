from fastapi import FastAPI
from app.schemas.event import EventCreate
app = FastAPI()


@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/events")
def create_event(event: EventCreate): 
    return {
        "message": "event received", 
        "event": event
    }