from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request
from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface
import os
from dotenv import load_dotenv
import threading

load_dotenv()

app = FastAPI()

ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")
AGENT_ID = os.getenv("AGENT_ID")

app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")
templates = Jinja2Templates(directory="frontend")

# Global variables to manage conversation state
conversation_instance = None
conversation_thread = None

@app.get("/")
async def read_index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

def run_conversation():
    global conversation_instance
    elevenlabs_client = ElevenLabs(api_key=ELEVENLABS_API_KEY)

    conversation_instance = Conversation(
        elevenlabs_client,
        agent_id=AGENT_ID,
        requires_auth=bool(ELEVENLABS_API_KEY),
        audio_interface=DefaultAudioInterface(),
        callback_user_transcript=lambda transcript: print(f"User: {transcript}"),
        callback_agent_response=lambda response: print(f"Agent: {response}"),
    )

    conversation_instance.start_session()
    conversation_id = conversation_instance.wait_for_session_end()
    print(f"Conversation ID: {conversation_id}")

@app.post("/start")
async def start_conversation():
    global conversation_thread
    
    if conversation_thread and conversation_thread.is_alive():
        return {"message": "Conversation already in progress."}

    conversation_thread = threading.Thread(target=run_conversation)
    conversation_thread.start()
    
    return {"message": "Conversation started."}

@app.post("/stop")
async def stop_conversation():
    global conversation_instance
    
    if conversation_instance:
        conversation_instance.end_session()
        return {"message": "Conversation ended."}
    
    return {"message": "No active conversation."}