
from fastapi import FastAPI
from pydantic import BaseModel
from database import create_table, save_email, get_emails

from main import analyze_email
from reply import generate_reply
from database import create_table, save_email, show_emails

app = FastAPI(title="Smart Email Assistant")

create_table()


class EmailRequest(BaseModel):
    email: str


@app.get("/")
def home():
    return {"message": "Smart Email Assistant API is running"}


@app.post("/analyze-email")
def analyze(request: EmailRequest):

    result = analyze_email(request.email)

    save_email(request.email, result)

    return result


@app.post("/generate-reply")
def reply(request: EmailRequest):

    result = analyze_email(request.email)

    generated_reply = generate_reply(request.email, result)

    return {
        "analysis": result,
        "suggested_reply": generated_reply
    }

@app.get("/emails")
def get_all_emails():

    return get_emails()
