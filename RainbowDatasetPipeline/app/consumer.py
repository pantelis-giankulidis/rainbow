import logging

from app.dedupe import already_processed, mark_processed
from app.s3_writer import write_record
from app.graph import event_message_graph_db_pipeline
from message_validator import MessageValidator

log = logging.getLogger("rainbow-dataset-pipeline")
validator = MessageValidator()

def process_payload(payload: dict) -> None:
    """Process one payload received from message-polisher."""
    validator.validate_keys(payload)
    validator.validate_values(payload)
    dedupe_key = payload.get("message_id") or payload.get("dedupe_key")
    if dedupe_key and already_processed(dedupe_key):
        log.info("Skipping duplicate message: %s", dedupe_key)
        return
    enriched_payload = event_message_graph_db_pipeline(payload)
    log.info("Payload enriched from graph relationships: %s", enriched_payload)
    s3_key = write_record(enriched_payload)
    if dedupe_key:
        mark_processed(dedupe_key)
    log.info("Wrote %s to datalake", s3_key)
