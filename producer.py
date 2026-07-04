from time import sleep
from datetime import datetime
import uuid
from confluent_kafka import Producer
import json
producer = Producer({'bootstrap.servers':'localhost:9092'})


def delivery_callback(err, msg):
    if err:
        print(f"Delivery failed: {err}")
    else:
        print(f"Delivered {msg.value().decode('utf-8')}")
        print(f"Delivered to {msg.topic()} : partition {msg.partition()} : at offset {msg.offset()}")
user = ['Shouq', 'Lama', 'Asma', 'Sarah', 'Shouq', 'Shahad']
items = ['Beef Burger', 'Green Salad', 'Ice Cream', 'Pizza', 'Pasta', 'Acai']
quantity = [3, 6, 4, 2 , 5, 1]

for i in range(6):
    print(datetime.now())
    
    order = {
    "order_id" : str(uuid.uuid4()),
    "user": user[i],
    "item": items[i],
    "quantity": quantity[i]
    }

    enc_order = json.dumps(order).encode("utf-8")

    producer.produce(
    topic="orders",
    value=enc_order,
    callback=delivery_callback
    )

    sleep(3)




producer.flush()






