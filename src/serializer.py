"""WebSocket serializer — translates JSON messages ↔ Pipecat frames."""
import json
from loguru import logger
from pipecat.frames.frames import Frame, LLMMessagesAppendFrame, OutputTransportMessageFrame
from pipecat.serializers.base_serializer import FrameSerializer


class YouTubeBotSerializer(FrameSerializer):
    """
    Inbound : JSON {type: 'user-chat-message', text} → LLMMessagesAppendFrame
    Outbound: OutputTransportMessageFrame             → JSON string
    """

    async def deserialize(self, data: str | bytes) -> Frame | None:
        if isinstance(data, bytes):
            logger.trace(f"Serializer: ignoring binary frame ({len(data)} bytes)")
            return None
        try:
            msg = json.loads(data)
            msg_type = msg.get("type")
            logger.debug(f"Serializer ← WS | type='{msg_type}'")

            if msg_type == "user-chat-message":
                text = msg.get("text", "").strip()
                if not text:
                    logger.warning("Serializer: empty message, skipping")
                    return None
                logger.info(f"Serializer ▶ LLM | '{text}'")
                return LLMMessagesAppendFrame(
                    messages=[{"role": "user", "content": text}],
                    run_llm=True,
                )
            logger.warning(f"Serializer: unknown type '{msg_type}'")
        except json.JSONDecodeError as e:
            logger.error(f"Serializer: JSON error: {e}")
        except Exception as e:
            logger.exception(f"Serializer: unexpected error: {e}")
        return None

    async def serialize(self, frame: Frame) -> str | bytes | None:
        if isinstance(frame, OutputTransportMessageFrame):
            payload = json.dumps(frame.message)
            logger.debug(f"Serializer → WS | {payload[:100]}")
            return payload
        return None
