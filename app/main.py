from fastapi import FastAPI
from pydantic import BaseModel, Field

from app.agents.chatbot_agent import ChatbotAgent


app = FastAPI(
    title="EPEX Agent Service",
    version="1.0.0"
)

agent = ChatbotAgent()


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    message: str
    history: list[ChatMessage] = Field(default_factory=list)

class ChatResponse(BaseModel):
    response: str


@app.get("/")
def root():
    return {
        "message": "EPEX Agent Service is running"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    history = [
        {
            "role": item.role,
            "content": item.content
        }
        for item in request.history
    ]

    response = agent.chat(
        message=request.message,
        history=history
    )

    return ChatResponse(
        response=response
    )