from fastapi import FastAPI
from pydantic import BaseModel
from app.chatbot import get_bot_response
from app.database import init_db, log_interaction

app = FastAPI()
init_db()

# Dummy FAQ
FAQ_CONTEXT = """
We offer 24/7 customer support. Shipping takes 3-5 business days.
Returns are accepted within 30 days of purchase.
"""

class UserQuery(BaseModel):
    question: str
    user_id: str

@app.post("/chat/")
async def chat(query: UserQuery):
    response = get_bot_response(FAQ_CONTEXT, query.question)
    log_interaction(query.user_id, query.question, response)
    return {"reply": response}
