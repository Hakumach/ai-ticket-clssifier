from fastapi import FastAPI
from pydantic import BaseModel
from app.classifier import classify_ticket

app = FastAPI()


class Ticket(BaseModel):
    text: str


@app.get("/")
async def root():
    return {"message": "AI Ticket Classifier API Running"}


@app.post("/classify")
async def classify(ticket: Ticket):
    category = classify_ticket(ticket.text)

    return {
        "ticket": ticket.text,
        "category": category
    }