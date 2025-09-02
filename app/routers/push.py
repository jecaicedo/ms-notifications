from fastapi import APIRouter

router = APIRouter()

@router.post("/send")
def send_push_notification(device_id: str, title: str, message: str):
    return {"message": f"Notificación push enviada a {device_id}: {title} - {message}"}
