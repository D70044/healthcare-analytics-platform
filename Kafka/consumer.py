from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    "healthcare-events",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    enable_auto_commit=True,
    group_id="healthcare-consumer-group",
    value_deserializer=lambda x: json.loads(x.decode("utf-8"))
)

print("Consumer started. Waiting for events...")

for message in consumer:
    print(f"Received event: {message.value}")