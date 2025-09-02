from fastapi import APIRouter

router = APIRouter()

@router.post("/send")
def send_sms_notification(to: str, message: str):
    return {"message": f"SMS enviado a {to}: {message}"}
