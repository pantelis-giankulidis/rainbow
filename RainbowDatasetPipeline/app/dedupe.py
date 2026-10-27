import logging
import threading
import time
import uuid

import boto3
from botocore.exceptions import ClientError

from app.config import settings

log = logging.getLogger(__name__)

_dynamodb = boto3.resource(
    "dynamodb",
    endpoint_url=settings.aws_endpoint_url,
    region_name=settings.aws_default_region,
    aws_access_key_id=settings.aws_access_key_id,
    aws_secret_access_key=settings.aws_secret_access_key,
)
_table = _dynamodb.Table(settings.dynamodb_dedupe_table)


class LeaseLostError(RuntimeError):
    """Raised when this worker no longer owns a message claim."""


class MessageLease:
    def __init__(self, dedupe_key: str, token: str):
        self.dedupe_key = dedupe_key
        self.token = token
        self._stop = threading.Event()
        self._lost = threading.Event()
        self._heartbeat_thread = threading.Thread(
            target=self._heartbeat, name="dynamodb-dedupe-heartbeat", daemon=True
        )

    def __enter__(self):
        self._heartbeat_thread.start()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self._stop.set()
        self._heartbeat_thread.join()
        if exc_type is None:
            self.assert_owned()
            complete_claim(self.dedupe_key, self.token)
        return False

    def assert_owned(self) -> None:
        if self._lost.is_set():
            raise LeaseLostError(f"Lease lost for message {self.dedupe_key}")

    def _heartbeat(self) -> None:
        interval = max(1, settings.dedupe_lease_seconds // 3)
        while not self._stop.wait(interval):
            now = int(time.time())
            try:
                _table.update_item(
                    Key={"dedupe_key": self.dedupe_key},
                    UpdateExpression=(
                        "SET lease_expires_at = :expiry, expires_at = :expiry, "
                        "updated_at = :now"
                    ),
                    ConditionExpression=(
                        "lease_token = :token AND #status = :processing "
                        "AND lease_expires_at >= :now"
                    ),
                    ExpressionAttributeNames={"#status": "status"},
                    ExpressionAttributeValues={
                        ":token": self.token,
                        ":processing": "processing",
                        ":expiry": now + settings.dedupe_lease_seconds,
                        ":now": now,
                    },
                )
            except ClientError as exc:
                if exc.response.get("Error", {}).get("Code") == "ConditionalCheckFailedException":
                    self._lost.set()
                else:
                    log.exception("DynamoDB lease heartbeat failed")
                    self._lost.set()
                return
            except Exception:
                log.exception("DynamoDB lease heartbeat failed")
                self._lost.set()
                return


def claim_message(dedupe_key: str) -> MessageLease | None:
    """Atomically claim a new or expired message lease; return None if busy/done."""
    now = int(time.time())
    token = f"{now}:{uuid.uuid4()}"
    try:
        _table.update_item(
            Key={"dedupe_key": dedupe_key},
            UpdateExpression=(
                "SET lease_token = :token, lease_expires_at = :expiry, "
                "expires_at = :expiry, #status = :processing, updated_at = :now"
            ),
            ConditionExpression="attribute_not_exists(dedupe_key) OR expires_at < :now",
            ExpressionAttributeNames={"#status": "status"},
            ExpressionAttributeValues={
                ":token": token,
                ":expiry": now + settings.dedupe_lease_seconds,
                ":processing": "processing",
                ":now": now,
            },
        )
    except ClientError as exc:
        if exc.response.get("Error", {}).get("Code") == "ConditionalCheckFailedException":
            return None
        raise
    return MessageLease(dedupe_key, token)


def complete_claim(dedupe_key: str, token: str) -> None:
    """Complete only while this worker still owns the unexpired lease."""
    now = int(time.time())
    _table.update_item(
        Key={"dedupe_key": dedupe_key},
        UpdateExpression=(
            "SET #status = :complete, completed_at = :now, expires_at = :expiry "
            "REMOVE lease_expires_at"
        ),
        ConditionExpression=(
            "lease_token = :token AND #status = :processing "
            "AND lease_expires_at >= :now"
        ),
        ExpressionAttributeNames={"#status": "status"},
        ExpressionAttributeValues={
            ":token": token,
            ":processing": "processing",
            ":complete": "complete",
            ":now": now,
            ":expiry": now + settings.dedupe_ttl_seconds,
        },
    )
