from kafka import KafkaConsumer
import json
import pandas as pd

consumer = KafkaConsumer(
    'food_orders',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda m: json.loads(m.decode('utf-8'))
)

orders = []

for message in consumer:

    data = message.value
    print("Order Received:", data)

    orders.append(data)

    df = pd.DataFrame(orders)
    df.to_csv("food_orders.csv", index=False)