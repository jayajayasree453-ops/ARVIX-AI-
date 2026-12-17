
import re

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

from backend.assistant import ask_ai
from backend.voice import speak, listen
from backend.automation import open_application, close_application
from backend.memory import save_memory, get_memories, search_memory


app = FastAPI(
    title="ARVIX AI",
    description="Your Intelligent Personal Desktop Assistant",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Store application waiting for close confirmation
pending_close_app = None


@app.get("/")
def home():
    return {
        "project": "ARVIX AI",
        "message": "Your AI Assistant is running!",
        "status": "Online"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }


# AI Chat
@app.post("/chat")
def chat(message: str):
    answer = ask_ai(message)
    return {"response": answer}


# Voice Commands
@app.post("/voice/listen")
def voice_listen():
    global pending_close_app

    text = listen(5)
    command = text.strip().lower()

    # Remove assistant name
    command = re.sub(
        r"^(hey |hi )?arvix[\s,]*",
        "",
        command
    )

    # Handle close confirmation
    if pending_close_app:

        if command in [
            "yes",
            "yes close it",
            "confirm",
            "confirm close"
        ]:

            app_name = pending_close_app
            pending_close_app = None

            result = close_application(app_name)

            return {
                "recognized_text": text,
                "action": "application_close",
                "result": result
            }

        elif command in [
            "no",
            "cancel",
            "don't close",
            "do not close"
        ]:

            pending_close_app = None

            return {
                "recognized_text": text,
                "action": "cancelled",
                "result": "Close action cancelled."
            }

        else:
            return {
                "recognized_text": text,
                "action": "confirmation_required",
                "result": "Please say Yes or No."
            }

    # Detect close application command
    close_match = re.match(
        r"^(?:please )?close\s+(?:the )?(.+)$",
        command
    )

    if close_match:

        pending_close_app = close_match.group(1).strip()

        return {
            "recognized_text": text,
            "action": "confirmation_required",
            "result": (
                f"Do you want to close "
                f"{pending_close_app}? Say Yes or No."
            )
        }

    # Detect open application command
    open_match = re.match(
        r"^(?:please )?(?:open|launch|start|run)\s+(?:the )?(.+)$",
        command
    )

    if open_match:

        app_name = open_match.group(1).strip()

        result = open_application(app_name)

        return {
            "recognized_text": text,
            "action": "application_open",
            "result": result
        }

    return {
        "recognized_text": text,
        "action": "chat",
        "result": "No application command detected."
    }


# Voice Output
@app.post("/voice/speak")
def voice_speak(message: str):
    speak(message)

    return {
        "status": "Speaking"
    }


# Manual Application Opening
@app.post("/automation/open")
def automation_open(app_name: str):
    result = open_application(app_name)

    return {
        "result": result
    }


# Personal Memory Save
@app.post("/memory/save")
def memory_save(key: str, value: str):
    result = save_memory(key, value)

    return {
        "result": result
    }


# Get All Memories
@app.get("/memory")
def memory_get():
    return {
        "memories": get_memories()
    }


# Search Memories
@app.get("/memory/search")
def memory_search(keyword: str):
    return {
        "results": search_memory(keyword)
    }


# Assistant Status
@app.get("/assistant")
def assistant_status():
    return {
        "assistant": "ARVIX AI",
        "status": "Ready",
        "voice": "Configured",
        "ai_engine": "Ollama llama3.2:1b",
        "automation": "Enabled",
        "memory": "Enabled"
    }
