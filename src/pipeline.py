"""Pipeline factory — assembles the Pipecat pipeline for a WebSocket session."""
from loguru import logger
from pipecat.pipeline.pipeline import Pipeline
from pipecat.services.ollama.llm import OLLamaLLMService
from pipecat.transports.websocket.fastapi import FastAPIWebsocketTransport, FastAPIWebsocketParams
from pipecat.processors.aggregators.llm_context import LLMContext
from pipecat.processors.aggregators.llm_response_universal import LLMContextAggregatorPair

from .config import OLLAMA_BASE_URL, SYSTEM_PROMPT
from .serializer import YouTubeBotSerializer
from .tts import EdgeTTSService
from .tools import TOOLS_SCHEMA, handle_search, handle_select


def build_pipeline(websocket, model_name: str):
    """Create and return (pipeline, transport) for one WebSocket session."""
    logger.info(f"Pipeline: building (model={model_name})")

    transport = FastAPIWebsocketTransport(
        websocket=websocket,
        params=FastAPIWebsocketParams(add_wav_header=True, serializer=YouTubeBotSerializer()),
    )

    llm = OLLamaLLMService(
        settings=OLLamaLLMService.Settings(model=model_name),
        base_url=OLLAMA_BASE_URL,
        retry_timeout_secs=60.0,
        retry_on_timeout=True,
    )
    logger.debug(f"Pipeline: LLM ready ({OLLAMA_BASE_URL})")

    tts = EdgeTTSService()

    context = LLMContext(
        messages=[{"role": "system", "content": SYSTEM_PROMPT}],
        tools=TOOLS_SCHEMA,
    )
    user_agg, assistant_agg = LLMContextAggregatorPair(context)
    logger.debug("Pipeline: context + aggregators ready")

    llm.register_function("search_youtube", handle_search)
    llm.register_function("select_video",   handle_select)

    pipeline = Pipeline([
        transport.input(),
        user_agg,
        llm,
        assistant_agg,
        tts,
        transport.output(),
    ])
    logger.info("Pipeline: Transport.in → UserAgg → LLM → AssistAgg → TTS → Transport.out")
    return pipeline, transport
