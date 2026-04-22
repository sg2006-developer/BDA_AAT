from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

foods = ["Pizza", "Burger", "Pasta", "Sandwich", "Biryani"]
restaurants = ["Dominos", "KFC", "McDonalds", "Subway", "Local Kitchen"]

while True:

    order = {
        "order_id": random.randint(1000,9999),
        "food": random.choice(foods),
        "restaurant": random.choice(restaurants),
        "quantity": random.randint(1,5)
    }

    producer.send("food_orders", value=order)

    print("Order Sent:", order)

    time.sleep(2)