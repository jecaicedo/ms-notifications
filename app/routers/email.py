from fastapi import APIRouter

router = APIRouter()

@router.post("/send")
def send_email_notification(to: str, subject: str, body: str):
    return {"message": f"Email enviado a {to} con asunto '{subject}'"}
