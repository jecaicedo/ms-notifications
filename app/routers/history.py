from fastapi import APIRouter
from datetime import datetime

router = APIRouter()

history = []

@router.post("/log")
def log_notification(type: str, recipient: str, content: str):
    record = {
        "type": type,
        "recipient": recipient,
        "content": content,
        "timestamp": datetime.utcnow().isoformat()
    }
    history.append(record)
    return {"message": "Notificación registrada", "record": record}

@router.get("/")
def get_history():
    return {"history": history}
