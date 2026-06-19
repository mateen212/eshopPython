import sys
from loguru import logger
from app.settings import settings

def setup_logging():
    logger.remove()
    logger.add(
        "logs/application.log",
        rotation="1 day",
        retention="7 days",
        level=settings.log_level,
        format="{time} {level} {message}"
    )
    logger.add(sys.stderr, level=settings.log_level)
