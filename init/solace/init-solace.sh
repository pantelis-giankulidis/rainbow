#!/bin/sh
set -e

HOST="${SOLACE_HOST:-solace}"
PORT="${SOLACE_WEB_PORT:-8080}"
VPN="${SOLACE_VPN:-default}"
BASE="http://${HOST}:${PORT}/SEMP/v2/config/msgVpns/${VPN}"
AUTH="admin:admin"

create_queue() {
  name="$1"
  dmq="$2"

  if [ -n "$dmq" ]; then
    dead_msg_queue="\"deadMsgQueue\":\"${dmq}\","
  else
    dead_msg_queue=""
  fi

  echo "==> Creating queue: ${name}"
  curl -sf -u "$AUTH" -X POST "${BASE}/queues" \
    -H "Content-Type: application/json" \
    -d "{
          \"queueName\": \"${name}\",
          \"egressEnabled\": true,
          \"ingressEnabled\": true,
          \"permission\": \"consume\",
          \"accessType\": \"exclusive\",
          ${dead_msg_queue}
          \"maxMsgSpoolUsage\": 1500
        }" > /dev/null || echo "    (may already exist, continuing)"
}

echo "Waiting for Solace SEMP API..."
until curl -sf -u "$AUTH" "http://${HOST}:${PORT}/SEMP/v2/monitor/about" > /dev/null; do
  sleep 2
done

# 1. Dead letter queue first (no DMQ of its own)
create_queue "${SOLACE_DLQ:-dead-letter-queue}" ""

# 2. The 4 working queues, all pointing at the DLQ for undeliverable messages
create_queue "${SOLACE_QUEUE_1:-ingest-queue-1}" "${SOLACE_DLQ:-dead-letter-queue}"
create_queue "${SOLACE_QUEUE_2:-ingest-queue-2}" "${SOLACE_DLQ:-dead-letter-queue}"
create_queue "${SOLACE_QUEUE_3:-graph-update-queue}" "${SOLACE_DLQ:-dead-letter-queue}"
create_queue "${SOLACE_QUEUE_4:-notify-queue}" "${SOLACE_DLQ:-dead-letter-queue}"

echo "==> Solace queue provisioning complete"