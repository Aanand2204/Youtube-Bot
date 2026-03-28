"""LLM tool definitions and handler callbacks."""
from loguru import logger
from pipecat.frames.frames import OutputTransportMessageFrame
from pipecat.services.llm_service import FunctionCallParams
from pipecat.adapters.schemas.function_schema import FunctionSchema
from pipecat.adapters.schemas.tools_schema import ToolsSchema
from .youtube_utils import search_youtube


# ── Tool schemas (sent to LLM so it knows these tools exist) ─────────────────
SEARCH_TOOL = FunctionSchema(
    name="search_youtube",
    description="Search YouTube for videos matching a query. Always call this when the user asks for videos.",
    properties={"query": {"type": "string", "description": "The search query"}},
    required=["query"],
)

SELECT_TOOL = FunctionSchema(
    name="select_video",
    description="Play or open a specific YouTube video. Call this when the user says play/watch/open.",
    properties={
        "video_id": {"type": "string", "description": "YouTube video ID"},
        "title":    {"type": "string", "description": "Video title"},
    },
    required=["video_id", "title"],
)

TOOLS_SCHEMA = ToolsSchema(standard_tools=[SEARCH_TOOL, SELECT_TOOL])


# ── Tool handlers (called by Pipecat when LLM invokes a tool) ────────────────
async def handle_search(params: FunctionCallParams):
    query = params.arguments.get("query", "")
    logger.info(f"Tool ▶ search_youtube | query='{query}'")
    try:
        results = search_youtube(query)
        logger.info(f"Tool ◀ search_youtube | {len(results)} results")
        for i, r in enumerate(results):
            logger.debug(f"  [{i+1}] {r.get('id')} — {r.get('title','')[:60]}")
    except Exception as e:
        logger.exception(f"Tool ✗ search_youtube: {e}")
        results = []

    await params.llm.push_frame(OutputTransportMessageFrame(
        message={"type": "search-results", "results": results}
    ))
    await params.result_callback({
        "summary": f"Found {len(results)} videos for '{query}'.",
        "results": results,
    })


async def handle_select(params: FunctionCallParams):
    video_id = params.arguments.get("video_id", "")
    title    = params.arguments.get("title", "unknown")
    logger.info(f"Tool ▶ select_video | '{title}' ({video_id})")
    await params.llm.push_frame(OutputTransportMessageFrame(
        message={"type": "redirect", "video_id": video_id}
    ))
    await params.result_callback({"status": "redirecting", "title": title})
    logger.info(f"Tool ◀ select_video | redirect queued")
