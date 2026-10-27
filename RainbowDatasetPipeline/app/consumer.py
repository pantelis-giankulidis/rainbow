import logging

from app.dedupe import claim_message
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
    if not dedupe_key:
        enriched_payload = event_message_graph_db_pipeline(payload)
        log.info("Payload enriched from graph relationships: %s", enriched_payload)
        s3_key = write_record(enriched_payload)
        log.info("Wrote %s to datalake", s3_key)
        return

    lease = claim_message(str(dedupe_key))
    if lease is None:
        log.info("Skipping already claimed or processed message: %s", dedupe_key)
        return
    with lease:
        enriched_payload = event_message_graph_db_pipeline(payload)
        log.info("Payload enriched from graph relationships: %s", enriched_payload)
        lease.assert_owned()
        s3_key = write_record(enriched_payload, idempotency_key=str(dedupe_key))
    log.info("Wrote %s to datalake", s3_key)
