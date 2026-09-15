import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import settings
from app.consumer import start_consumer_in_background

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("message-polisher")
_messaging_service = None
_receivers = []


@asynccontextmanager
async def lifespan(app: FastAPI):
    global _messaging_service, _receivers
    try:
        _messaging_service, _receivers = start_consumer_in_background()
    except Exception:
        log.exception("Could not start Solace consumers on startup")
    yield
    if _messaging_service:
        _messaging_service.disconnect()


app = FastAPI(title="message-polisher", lifespan=lifespan)


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "message-polisher",
        "queues": [queue for _, queue, _ in settings.queue_consumers],
    }
