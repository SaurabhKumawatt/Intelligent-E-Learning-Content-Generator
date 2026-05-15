from loguru import logger
from core.config import settings
import sys

logger.remove()

logger.add(
    sys.stdout,
    level=settings.LOG_LEVEL,
    format="{time} | {level} | {message}"
)

logger.add(
    settings.LOG_DIR / "app.log",
    rotation="10 MB",
    retention="10 days",
    level=settings.LOG_LEVEL
)