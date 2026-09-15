import logging

from fastapi import FastAPI, HTTPException

from app.consumer import process_payload

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("rainbow-dataset-pipeline")

app = FastAPI(title="rainbow-dataset-pipeline")

def main():
    return app

@app.get("/health")
def health():
    return {"status": "ok", "service": "rainbow-dataset-pipeline"}


@app.post("/messages")
def receive_message(payload: dict):
    try:
        process_payload(payload)
    except Exception as exc:
        log.exception("Failed to process forwarded message")
        raise HTTPException(status_code=500, detail="Message processing failed") from exc
    return {"status": "accepted", "message_id": payload.get("message_id")}
