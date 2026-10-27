#!/bin/sh
set -e

TABLE_NAME="${DYNAMODB_DEDUPE_TABLE:-dedupe-table}"
ENDPOINT="${AWS_ENDPOINT_URL:-http://localstack:4566}"

echo "==> Ensuring empty DynamoDB dedupe table exists: ${TABLE_NAME}"
if ! aws --endpoint-url="$ENDPOINT" dynamodb describe-table \
  --table-name "$TABLE_NAME" >/dev/null 2>&1; then
  aws --endpoint-url="$ENDPOINT" dynamodb create-table \
    --table-name "$TABLE_NAME" \
    --attribute-definitions AttributeName=dedupe_key,AttributeType=S \
    --key-schema AttributeName=dedupe_key,KeyType=HASH \
    --billing-mode PAY_PER_REQUEST >/dev/null
fi

aws --endpoint-url="$ENDPOINT" dynamodb wait table-exists \
  --table-name "$TABLE_NAME"

aws --endpoint-url="$ENDPOINT" dynamodb update-time-to-live \
  --table-name "$TABLE_NAME" \
  --time-to-live-specification "Enabled=true, AttributeName=expires_at" \
  >/dev/null || true

echo "==> DynamoDB dedupe table ready (no items inserted)"
