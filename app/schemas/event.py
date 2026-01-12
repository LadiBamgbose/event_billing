from pydantic import BaseModel
from typing import Dict, Any


class EventCreate(BaseModel):
    workspace_id: str
    event_type: str
    payload: Dict[str, Any]
