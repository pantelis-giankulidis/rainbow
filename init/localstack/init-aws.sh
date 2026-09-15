#!/bin/sh
set -e

export AWS_ACCESS_KEY_ID="${AWS_ACCESS_KEY_ID:-test}"
export AWS_SECRET_ACCESS_KEY="${AWS_SECRET_ACCESS_KEY:-test}"
export AWS_DEFAULT_REGION="${AWS_DEFAULT_REGION:-us-east-1}"
ENDPOINT="${AWS_ENDPOINT_URL:-http://localstack:4566}"

echo "==> Creating S3 datalake bucket: ${S3_BUCKET:-datalake}"
aws --endpoint-url="$ENDPOINT" s3 mb "s3://${S3_BUCKET:-datalake}" || true

echo "==> Creating DynamoDB dedupe table: ${DYNAMODB_DEDUPE_TABLE:-dedupe-table}"
aws --endpoint-url="$ENDPOINT" dynamodb create-table \
  --table-name "${DYNAMODB_DEDUPE_TABLE:-dedupe-table}" \
  --attribute-definitions AttributeName=dedupe_key,AttributeType=S \
  --key-schema AttributeName=dedupe_key,KeyType=HASH \
  --billing-mode PAY_PER_REQUEST \
  || echo "    (table may already exist, continuing)"

echo "==> Enabling TTL on dedupe table (auto-expire old dedupe keys)"
aws --endpoint-url="$ENDPOINT" dynamodb update-time-to-live \
  --table-name "${DYNAMODB_DEDUPE_TABLE:-dedupe-table}" \
  --time-to-live-specification "Enabled=true, AttributeName=expires_at" \
  || true

echo "==> LocalStack init complete"