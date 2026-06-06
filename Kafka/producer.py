from kafka import KafkaProducer
import json
import time
import random
from datetime import datetime

print("Starting Kafka Producer...")

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

statuses = ["Completed", "Cancelled", "No Show", "Scheduled"]

for i in range(1, 21):
    event = {
        "event_id": i,
        "patient_id": random.randint(1, 1000),
        "doctor_id": random.randint(1, 100),
        "appointment_status": random.choice(statuses),
        "event_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    producer.send("healthcare-events", event)
    print(f"Sent event: {event}")
    time.sleep(1)

producer.flush()
producer.close()

print("Producer finished sending events.")