"""ClawTube — FastAPI entry point."""
from fastapi import FastAPI, WebSocket, Request, Query
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, JSONResponse
import asyncio

from src.log_config import setup_logging
logger = setup_logging()

from src.config import OLLAMA_MODEL, HOST, PORT
from src.bot_orchestrator import YouTubeBot
from src.youtube_utils import search_youtube
from pipecat.pipeline.runner import PipelineRunner
from pipecat.pipeline.task import PipelineTask

app = FastAPI(title="ClawTube")
templates = Jinja2Templates(directory="templates")


# ── Fast search (no LLM) ──────────────────────────────────────────────────────
@app.get("/api/search")
async def api_search(q: str = Query(..., min_length=1)):
    logger.info(f"API /search: '{q}'")
    results = await asyncio.to_thread(search_youtube, q, 8)
    return JSONResponse({"results": results})


# ── Pages ─────────────────────────────────────────────────────────────────────
@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(request, "index.html", {"request": request})


@app.get("/video/{video_id}", response_class=HTMLResponse)
async def video_player(request: Request, video_id: str):
    return templates.TemplateResponse(request, "video.html", {"request": request, "video_id": video_id})


# ── WebSocket pipeline ────────────────────────────────────────────────────────
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    logger.info(f"WS: connected from {websocket.client.host}")

    try:
        bot = YouTubeBot(websocket, model_name=OLLAMA_MODEL)
        pipeline, _ = bot.create_pipeline()

        task   = PipelineTask(pipeline, idle_timeout_secs=None, enable_rtvi=False)
        runner = PipelineRunner(handle_sigint=False)
        await runner.run(task)

    except Exception as e:
        logger.exception(f"WS: pipeline error: {e}")
    finally:
        logger.info("WS: closing")
        try:
            from starlette.websockets import WebSocketState
            if websocket.client_state != WebSocketState.DISCONNECTED:
                await websocket.close()
        except RuntimeError:
            pass


if __name__ == "__main__":
    import uvicorn
    logger.info(f"Model  : {OLLAMA_MODEL}")
    logger.info(f"Open   : http://127.0.0.1:{PORT}")
    uvicorn.run(app, host=HOST, port=PORT)
