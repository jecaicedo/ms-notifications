from fastapi import FastAPI
from app.routers import email, sms, push, templates, history

app = FastAPI(
    title="Notifications API",
    description="Microservicio para gestión de notificaciones",
    version="1.0.0"
)

# Routers
app.include_router(email.router, prefix="/email", tags=["Email Notifications"])
app.include_router(sms.router, prefix="/sms", tags=["SMS Notifications"])
app.include_router(push.router, prefix="/push", tags=["Push Notifications"])
app.include_router(templates.router, prefix="/templates", tags=["Message Templates"])
app.include_router(history.router, prefix="/history", tags=["Notification History"])
