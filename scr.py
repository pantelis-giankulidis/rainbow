import json
from solace.messaging.messaging_service import MessagingService
from solace.messaging.resources.queue import Queue

broker_props = {
    "solace.messaging.transport.host": "tcp://localhost:55554",
    "solace.messaging.service.vpn-name": "default",
    "solace.messaging.authentication.scheme.basic.username": "default",
    "solace.messaging.authentication.scheme.basic.password": "default",
}

messaging_service = MessagingService.builder().from_properties(broker_props).build()
messaging_service.connect()

# Create Persistent Message Publisher
publisher = messaging_service.create_persistent_message_publisher_builder().build()
publisher.start()

# Target your specific queue
target_queue = Queue.durable_exclusive_queue("http:sol-1")

payload = json.dumps({"test_id": 101, "status": "QUEUED_PAYLOAD"})
outbound_msg = messaging_service.message_builder().build(payload)

# Publish directly to the queue
publisher.publish(outbound_msg, destination=target_queue)

print(f"Message published directly to queue: {target_queue.get_name()}")

publisher.terminate()
messaging_service.disconnect()