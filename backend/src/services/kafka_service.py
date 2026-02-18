"""
Kafka service for event publishing
"""
from typing import Dict, Any
import json
from datetime import datetime
import asyncio
from aiokafka import AIOKafkaProducer
import os


class KafkaService:
    def __init__(self):
        self.bootstrap_servers = os.getenv("KAFKA_BROKER_URL", "localhost:9092")
        self.kafka_enabled = os.getenv("KAFKA_ENABLED", "false").lower() == "true"
        self.producer = None
        self.connected = False

    async def connect(self):
        """Connect to Kafka."""
        if not self.kafka_enabled:
            print("Kafka is disabled for local development. Set KAFKA_ENABLED=true to enable.")
            self.connected = False
            return
        
        try:
            self.producer = AIOKafkaProducer(
                bootstrap_servers=self.bootstrap_servers,
                value_serializer=lambda v: json.dumps(v).encode('utf-8')
            )
            await self.producer.start()
            self.connected = True
            print("Connected to Kafka")
        except Exception as e:
            print(f"Failed to connect to Kafka: {str(e)}. Running without Kafka.")
            self.connected = False

    async def disconnect(self):
        """Disconnect from Kafka."""
        if self.producer:
            await self.producer.stop()

    async def publish_event(self, topic: str, data: Dict[str, Any]):
        """Publish an event to a Kafka topic."""
        if not self.connected:
            print(f"Kafka not connected. Event not published to topic '{topic}': {data}")
            return

        # Add timestamp to the event
        event_data = {
            "timestamp": datetime.now().isoformat(),
            "event_type": topic,
            "payload": data
        }

        try:
            await self.producer.send_and_wait(topic, event_data)
            print(f"Published event to topic '{topic}': {event_data}")
        except Exception as e:
            print(f"Failed to publish event to topic '{topic}': {str(e)}")

    async def create_topic_if_not_exists(self, topic: str, num_partitions: int = 6, replication_factor: int = 3):
        """Create a Kafka topic if it doesn't exist."""
        # This is a simplified implementation
        # In a real application, you would use the Kafka Admin client
        print(f"Creating topic '{topic}' with {num_partitions} partitions and replication factor {replication_factor}")


# Singleton instance
kafka_service = KafkaService()