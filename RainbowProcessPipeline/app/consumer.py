import logging

from app.dedupe import already_processed, mark_processed
from app.graph import event_message_graph_db_pipeline
from app.s3_writer import write_record

log = logging.getLogger("rainbow-process-pipeline")


def process_payload(payload: dict) -> None:
    """Process one payload received from message-polisher."""
    enriched_payload = event_message_graph_db_pipeline(payload)
    log.info("Payload enriched from graph relations: %s", enriched_payload)
    dedupe_key = (
        enriched_payload.get("message_id")
        or enriched_payload.get("dedupe_key")
        or enriched_payload.get("id")
    )
    if dedupe_key and already_processed(dedupe_key):
        log.info("Skipping duplicate message: %s", dedupe_key)
        return
    s3_key = write_record(enriched_payload)
    if dedupe_key:
        mark_processed(dedupe_key)
    log.info("Wrote %s to datalake", s3_key)
