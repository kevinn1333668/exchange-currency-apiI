import uuid

from loguru import logger
import sys

def setup_logging():
    logger.remove()

    logger.add(
        sys.stdout,
        level="INFO",
        enqueue=True,
        backtrace=True,
        diagnose=True,
        format="[{time:YYYY-MM-DD HH:mm:ss.SSS}] {level} {extra[request_id]} {message}",
    )

    logger.add(
        "logs/app.log",
        level="INFO",
        enqueue=True,
        rotation="10 MB",
        retention="14 days",
        compression="zip",
        format="[{time:YYYY-MM-DD HH:mm:ss.SSS}] {level} {extra[request_id]} {message}",
    )

def get_logger():
    return logger.bind(request_id='-')