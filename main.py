from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()

class ContactMessage(BaseModel):
    name: str
    email: EmailStr
    message: str = Field(
        min_length=10,
        description="Message must be at least 10 characters long"
    )
    subject: str = "General Inquiry"


@app.post("/contact")
def submit_contact(message: ContactMessage):

    return {
        "status": "success",
        "info": f"Message received from {message.name}.",
        "data": {
            "name": message.name,
            "email": message.email,
            "subject": message.subject
        }
    }