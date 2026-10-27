import io
import hashlib
from datetime import datetime, timezone
from typing import Any

import boto3
import pandas as pd
from botocore.exceptions import ClientError

from app.config import settings

_s3 = boto3.client(
    "s3",
    endpoint_url=settings.aws_endpoint_url,
    region_name=settings.aws_default_region,
    aws_access_key_id=settings.aws_access_key_id,
    aws_secret_access_key=settings.aws_secret_access_key,
)

SOURCE_NAME = "rainbow-dataset-pipeline"


def write_record(record: dict[str, Any], idempotency_key: str | None = None) -> str:
    """Writes a single record as a Parquet object, partitioned by UTC date.

    Key layout: raw/<source>/dt=YYYY-MM-DD/<epoch_ms>.parquet
    This is a simple one-record-per-file layout for clarity; batch several
    records into one DataFrame before writing if you need higher throughput.
    """
    now = datetime.now(timezone.utc)
    df = pd.DataFrame([record])

    buffer = io.BytesIO()
    df.to_parquet(buffer, engine="pyarrow", index=False)
    buffer.seek(0)

    if idempotency_key:
        stable_key = hashlib.sha256(idempotency_key.encode("utf-8")).hexdigest()
        key = f"raw/dedupe/{stable_key}.parquet"
    else:
        key = f"raw/{SOURCE_NAME}/dt={now:%Y-%m-%d}/{int(now.timestamp() * 1000)}.parquet"
    put_args = {"Bucket": settings.s3_bucket, "Key": key, "Body": buffer.getvalue()}
    if idempotency_key:
        put_args["IfNoneMatch"] = "*"
    try:
        _s3.put_object(**put_args)
    except ClientError as exc:
        if not idempotency_key or exc.response.get("ResponseMetadata", {}).get("HTTPStatusCode") != 412:
            raise
    return key
