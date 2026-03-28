"""
Bot orchestrator — thin entry point.
Imports are now split across focused modules in src/:
  config.py · serializer.py · tts.py · tools.py · pipeline.py
"""
from loguru import logger
from .config import OLLAMA_MODEL
from .pipeline import build_pipeline


class YouTubeBot:
    """Thin orchestrator — delegates pipeline construction to pipeline.py."""

    def __init__(self, websocket, model_name: str = OLLAMA_MODEL):
        self.websocket = websocket
        self.model_name = model_name
        logger.debug(f"YouTubeBot: model={model_name}")

    def create_pipeline(self):
        return build_pipeline(self.websocket, self.model_name)
