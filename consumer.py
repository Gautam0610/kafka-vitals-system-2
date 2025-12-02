import kafka
import json

# Kafka consumer configuration
consumer = kafka.KafkaConsumer(
    'vitals',
    bootstrap_servers=['localhost:9092'],  # Replace with your Kafka broker address
    auto_offset_reset='earliest',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

# Consume messages
for message in consumer:
    print(f'Received: {message.value}')