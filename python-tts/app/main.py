from fastapi import FastAPI
from tts import textToAudio
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from chat.llm import bot
import json

app = FastAPI()

origins = [
    "http://localhost",
    "http://localhost:5173",
    "http://localhost:5174",
    "https://avatar.sahilpatel.cloud",
    "http://avatar.sahilpatel.cloud"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Text(BaseModel):
    text: str


@app.post("/")
def root(body: Text):
    audio = textToAudio(body.text)
    return {
        "text": body.text,
        "audio": audio,
        "facialExpression": "default",
        "animation": "Idle",
    }


class ChatModel(BaseModel):
    message: str
    gender: str


@app.post("/chat")
async def chat(body: ChatModel):
    print('body', body)
    print('gender', body.gender)
    res = await bot(body.message)
    d = json.loads(res["answer"])

    voice = "af_heart" if body.gender == 'female' else "am_adam"
    audio = textToAudio(d['text'], voice)
    return {
        "text": d['text'],
        # "facialExpression": d['facialExpression'],
        # "animation": d['animation'],
        "facialExpression": "default",
        "animation": "Idle",
        "audio": audio,
    }
