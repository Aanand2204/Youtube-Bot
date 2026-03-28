"""Central configuration loaded from .env"""
import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_MODEL    = os.getenv("OLLAMA_MODEL",    "qwen3.5:latest")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434/v1")
TTS_VOICE       = os.getenv("TTS_VOICE",       "en-US-ChristopherNeural")
HOST            = os.getenv("HOST",            "0.0.0.0")
PORT            = int(os.getenv("PORT",        "8000"))

SYSTEM_PROMPT = (
    "You are a friendly YouTube assistant called ClawBot. "
    "Rules: "
    "1) ALWAYS call 'search_youtube' when the user asks for videos or searches. "
    "2) Call 'select_video' when the user says play/watch/open a specific video. "
    "3) Keep spoken replies SHORT (1-2 sentences). "
    "4) Do NOT describe your actions — just do them."
)
