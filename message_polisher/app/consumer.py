import json
import logging
import urllib.error
import urllib.request
import uuid

from solace.messaging.config.missing_resources_creation_configuration import (
    MissingResourcesCreationStrategy,
)
from solace.messaging.messaging_service import MessagingService, RetryStrategy
from solace.messaging.receiver.message_receiver import MessageHandler
from solace.messaging.resources.queue import Queue

from app.config import settings

log = logging.getLogger("message-polisher")


def _build_messaging_service() -> MessagingService:
    properties = {
        "solace.messaging.transport.host": f"tcp://{settings.solace_host}:{settings.solace_smf_port}",
        "solace.messaging.service.vpn-name": settings.solace_vpn,
        "solace.messaging.authentication.scheme.basic.username": settings.solace_user,
        "solace.messaging.authentication.scheme.basic.password": settings.solace_password,
    }
    return (
        MessagingService.builder()
        .from_properties(properties)
        .with_reconnection_retry_strategy(RetryStrategy.parametrized_retry(20, 3000))
        .build()
    )


def _payload_from_message(message) -> dict:
    raw_payload = message.get_payload_as_string()
    if raw_payload is None:
        raw_bytes = message.get_payload_as_bytes()
        raw_payload = raw_bytes.decode("utf-8") if raw_bytes is not None else None
    if raw_payload is None:
        raw_payload = message.get_payload_as_dictionary()
    if isinstance(raw_payload, str):
        raw_payload = json.loads(raw_payload)
    if not isinstance(raw_payload, dict):
        raise ValueError("Solace message payload must be a JSON object")
    return raw_payload


def _deliver(url: str, payload: dict) -> None:
    body = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        url, body, {"Content-Type": "application/json"}, method="POST"
    )
    try:
        with urllib.request.urlopen(request, timeout=settings.consumer_request_timeout_seconds) as response:
            if not 200 <= response.status < 300:
                raise RuntimeError(f"Consumer returned HTTP {response.status}")
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Unable to deliver message to {url}: {exc}") from exc


class ForwardingHandler(MessageHandler):
    def __init__(self, consumer_name: str, consumer_url: str, receiver):
        self.consumer_name = consumer_name
        self.consumer_url = consumer_url
        self.receiver = receiver

    def on_message(self, message):
        try:
            payload = _payload_from_message(message)
            payload = {**payload, "message_id": str(uuid.uuid4())}
            log.info("Received and polished message: %s", json.dumps(payload, sort_keys=True))
            _deliver(self.consumer_url, payload)
            log.info(
                "Forwarded message %s to the %s pipeline",
                payload["message_id"],
                self.consumer_name,
            )
        finally:
            self.receiver.ack(message)


def start_consumer_in_background() -> tuple[MessagingService, list]:
    service = _build_messaging_service()
    service.connect()
    receivers = []
    for consumer_name, queue_name, consumer_url in settings.queue_consumers:
        receiver = (
            service.create_persistent_message_receiver_builder()
            .with_missing_resources_creation_strategy(
                MissingResourcesCreationStrategy.DO_NOT_CREATE
            )
            .build(Queue.durable_exclusive_queue(queue_name))
        )
        receiver.start()
        receiver.receive_async(ForwardingHandler(consumer_name, consumer_url, receiver))
        receivers.append(receiver)
        log.info("Consuming from Solace queue '%s' for %s", queue_name, consumer_name)
    return service, receivers
