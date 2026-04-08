from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Message(BaseModel):
    message: str

@app.get("/")
async def read_root():
    return {"message": "Hello from API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.post("/echo")
async def echo_message(message: Message):
    return {"echo": message.message}
