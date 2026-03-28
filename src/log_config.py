"""
Centralized logging configuration for the YouTube Voice Bot.
Sets up loguru with both console and rotating file sinks.
"""
import sys
from loguru import logger
import os

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "bot.log")

def setup_logging():
    os.makedirs(LOG_DIR, exist_ok=True)

    # Remove default loguru handler
    logger.remove()

    # --- Console sink: color-coded, concise ---
    logger.add(
        sys.stderr,
        format=(
            "<green>{time:HH:mm:ss}</green> | "
            "<level>{level: <8}</level> | "
            "<cyan>{name}</cyan>:<cyan>{line}</cyan> - "
            "<level>{message}</level>"
        ),
        level="DEBUG",
        colorize=True,
    )

    # --- File sink: full detail, rotating ---
    logger.add(
        LOG_FILE,
        format=(
            "{time:YYYY-MM-DD HH:mm:ss.SSS} | "
            "{level: <8} | "
            "{name}:{function}:{line} - "
            "{message}"
        ),
        level="TRACE",           # capture everything including pipecat internals
        rotation="10 MB",        # new file every 10 MB
        retention="7 days",      # keep a week of logs
        compression="zip",       # compress old files
        backtrace=True,          # full stack traces on errors
        diagnose=True,           # variable values in tracebacks
        enqueue=True,            # async write (no blocking the pipeline)
    )

    logger.info(f"Logging initialised → console + {LOG_FILE}")
    return logger
