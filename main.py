import truststore

truststore.inject_into_ssl()  # שימוש בתעודות של Windows

from dotenv import load_dotenv
from fastapi import FastAPI
from openai import OpenAI
from pydantic import BaseModel

load_dotenv()
client = OpenAI()
app = FastAPI()


class ChatRequest(BaseModel):
    model: str
    message: str


@app.get("/models")
def get_models():
    return ["gpt-5.4-mini", "gpt-5.4"]


@app.post("/chat")
def chat(request: ChatRequest):
    response = client.responses.create(
        model=request.model,
        input=request.message,
    )
    return response.output_text