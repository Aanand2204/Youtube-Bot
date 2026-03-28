"""Edge-TTS service wrapper for Pipecat."""
import edge_tts
from loguru import logger
from pipecat.frames.frames import AudioRawFrame
from pipecat.services.tts_service import TTSService
from pipecat.services.settings import TTSSettings
from .config import TTS_VOICE


class EdgeTTSService(TTSService):
    def __init__(self, voice: str = TTS_VOICE, **kwargs):
        kwargs.setdefault("settings", TTSSettings(model="edge-tts", voice=voice, language="en"))
        super().__init__(**kwargs)
        self._voice = voice
        logger.debug(f"EdgeTTSService: voice={voice}")

    async def run_tts(self, text: str, context_id: str):
        logger.info(f"TTS ▶ '{text[:80]}{'...' if len(text) > 80 else ''}'")
        communicate = edge_tts.Communicate(text, self._voice)
        chunks = 0
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                chunks += 1
                yield AudioRawFrame(content=chunk["data"], sample_rate=24000, num_channels=1)
        logger.debug(f"TTS ◀ done ({chunks} chunks)")
