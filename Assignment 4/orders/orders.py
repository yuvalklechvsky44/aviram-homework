import json
import os
import sys
import time
from decimal import Decimal
from uuid import uuid4

import pika


def process(order):
    return {
        "id": order["id"],
        "status": "processed",
        "total_agorot": order["quantity"] * order["unit_price_agorot"],
    }


def publish(channel, queue, payload, reply_to=None):
    channel.basic_publish(
        exchange="",
        routing_key=queue,
        body=json.dumps(payload).encode(),
        mandatory=True,
        properties=pika.BasicProperties(
            delivery_mode=2,
            reply_to=reply_to,
        ),
    )


def run_worker(channel):
    def handle_order(ch, delivery, properties, body):
        order = json.loads(body)
        result = process(order)

        # Give the local demo enough time to show pods scaling up.
        time.sleep(1)

        publish(ch, properties.reply_to, result)
        ch.basic_ack(delivery.delivery_tag)
        print(f"Processed {result['id']}: {result['total_agorot']} agorot")

    channel.basic_qos(prefetch_count=1)
    channel.basic_consume(queue="orders", on_message_callback=handle_order)
    channel.start_consuming()


def run_demo(connection, channel):
    results_queue = f"results-{uuid4().hex}"
    channel.queue_declare(
        queue=results_queue,
        durable=True,
        arguments={"x-expires": 3600000},
    )

    expected = {}
    for number in range(1, 301):
        order = {
            "id": f"order-{number}",
            "quantity": number % 5 + 1,
            "unit_price_agorot": 2000,
        }
        expected[order["id"]] = order["quantity"] * 2000
        publish(channel, "orders", order, reply_to=results_queue)

    print("Submitted 300 orders")

    seen = set()
    deadline = time.monotonic() + 600

    while len(seen) < len(expected):
        if time.monotonic() > deadline:
            raise TimeoutError(f"Received {len(seen)} of 300 distinct results")

        delivery, _, body = channel.basic_get(queue=results_queue)
        if delivery is None:
            connection.sleep(0.5)
            continue

        result = json.loads(body)
        order_id = result["id"]

        if result["status"] != "processed" or result["total_agorot"] != expected[order_id]:
            raise ValueError(f"Incorrect result: {result}")

        if order_id == "order-42" and order_id not in seen:
            total = Decimal(result["total_agorot"]) / 100
            print(f"order-42: 3 × ₪20 = ₪{total:.2f} (processed)")

        seen.add(order_id)
        channel.basic_ack(delivery.delivery_tag)

    print("PASS: verified 300 distinct orders and their totals")


def main():
    params = pika.URLParameters(os.environ["AMQP_URL"])
    params.connection_attempts = 120
    params.retry_delay = 2

    with pika.BlockingConnection(params) as connection:
        channel = connection.channel()
        channel.queue_declare(queue="orders", durable=True)
        channel.confirm_delivery()

        if sys.argv[1] == "demo":
            run_demo(connection, channel)
        else:
            run_worker(channel)


if __name__ == "__main__":
    main()