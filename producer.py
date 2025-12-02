import kafka
import time
import random

# Kafka producer configuration
producer = kafka.KafkaProducer(
    bootstrap_servers=['localhost:9092'],  # Replace with your Kafka broker address
    value_serializer=lambda x: str(x).encode('utf-8')
)

# Kafka topic
topic = 'vitals'

# Simulate vital signs data
while True:
    vitals = {
        'heart_rate': random.randint(60, 100),
        'temperature': round(random.uniform(36.5, 37.5), 1),
        'blood_pressure': f'{random.randint(110, 130)}/{random.randint(70, 90)}'
    }

    # Send data to Kafka
    producer.send(topic, value=vitals)
    print(f'Sent: {vitals}')

    time.sleep(1)  # Send data every 1 second