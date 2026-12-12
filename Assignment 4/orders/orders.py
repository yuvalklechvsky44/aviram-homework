import json
import os
import sys
import time

import pika


QUEUE = "orders"


def send_orders(channel):
    for number in range(1, 301):
        order = {
            "id": number,
            "quantity": 3,
            "price": 20
        }

        channel.basic_publish(
            exchange="",
            routing_key=QUEUE,
            body=json.dumps(order)
        )

    print("Successfully submitted 300 orders")


def process_order(channel, method, properties, body):
    order = json.loads(body)

    total = order["quantity"] * order["price"]

    time.sleep(1)

    print(f"Order {order['id']} processed. Total: {total}")

    channel.basic_ack(method.delivery_tag)


def worker(channel):
    channel.basic_qos(prefetch_count=1)

    channel.basic_consume(
        queue=QUEUE,
        on_message_callback=process_order
    )

    print("Waiting for orders...")

    channel.start_consuming()


if __name__ == "__main__":
    params = pika.URLParameters(os.environ["AMQP_URL"])

    params.connection_attempts = 120
    params.retry_delay = 2

    connection = pika.BlockingConnection(params)
    channel = connection.channel()

    channel.queue_declare(queue=QUEUE, durable=True)

    if sys.argv[1] == "demo":
        send_orders(channel)
    else:
        worker(channel)

    connection.close()