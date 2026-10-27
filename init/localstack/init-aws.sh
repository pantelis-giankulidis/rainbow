#!/bin/sh
set -e

export AWS_ACCESS_KEY_ID="${AWS_ACCESS_KEY_ID:-test}"
export AWS_SECRET_ACCESS_KEY="${AWS_SECRET_ACCESS_KEY:-test}"
export AWS_DEFAULT_REGION="${AWS_DEFAULT_REGION:-us-east-1}"
ENDPOINT="${AWS_ENDPOINT_URL:-http://localstack:4566}"

echo "==> Creating S3 datalake bucket: ${S3_BUCKET:-datalake}"
aws --endpoint-url="$ENDPOINT" s3 mb "s3://${S3_BUCKET:-datalake}" || true

"$(dirname "$0")/init-dynamodb.sh"

echo "==> LocalStack init complete"
