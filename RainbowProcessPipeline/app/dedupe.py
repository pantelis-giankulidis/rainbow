import time

import boto3

from app.config import settings

_dynamodb = boto3.resource(
    "dynamodb",
    endpoint_url=settings.aws_endpoint_url,
    region_name=settings.aws_default_region,
    aws_access_key_id=settings.aws_access_key_id,
    aws_secret_access_key=settings.aws_secret_access_key,
)
_table = _dynamodb.Table(settings.dynamodb_dedupe_table)

DEDUPE_TTL_SECONDS = 24 * 60 * 60  # 1 day


def already_processed(dedupe_key: str) -> bool:
    """Returns True if this key was already seen (i.e. this message is a duplicate)."""
    resp = _table.get_item(Key={"dedupe_key": dedupe_key})
    return "Item" in resp


def mark_processed(dedupe_key: str) -> None:
    """Records that this key has now been processed, with a TTL so old keys expire."""
    _table.put_item(
        Item={
            "dedupe_key": dedupe_key,
            "processed_at": int(time.time()),
            "expires_at": int(time.time()) + DEDUPE_TTL_SECONDS,
        }
    )
