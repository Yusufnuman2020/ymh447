"""DivvyAkış demosu için sentetik istasyon telemetrisi üretir."""

import argparse
from datetime import datetime, timezone
import json
import random
import time

from kafka import KafkaProducer


def run(bootstrap, topic, cycles, interval):
    stations = {
        "ST-01": ("Lakefront", 24),
        "ST-02": ("Loop", 20),
        "ST-03": ("West Loop", 16),
    }
    rng = random.Random(421)
    producer = KafkaProducer(
        bootstrap_servers=bootstrap,
        acks="all",
        value_serializer=lambda event: json.dumps(event).encode("utf-8"),
    )
    try:
        for cycle in range(cycles):
            now = datetime.now(timezone.utc).isoformat(timespec="milliseconds")
            receipts = []
            for station_id, (name, capacity) in stations.items():
                bikes = cycle % 4 if station_id == "ST-02" else rng.randint(4, capacity)
                event = {
                    "event_id": f"{station_id}-{cycle:03}",
                    "event_time": now,
                    "station": name,
                    "bikes": bikes,
                    "capacity": capacity,
                }
                receipts.append(producer.send(topic, key=station_id.encode(), value=event))
            if cycle == 0:
                # Spark tarafındaki doğrulamanın hatalı sayımı filtrelediğini göster.
                invalid = dict(event, event_id="invalid", bikes=capacity + 1)
                receipts.append(producer.send(topic, key=b"invalid", value=invalid))
            for receipt in receipts:
                receipt.get(timeout=10)
            print(f"Tur {cycle + 1}/{cycles} Kafka tarafından onaylandı.", flush=True)
            if cycle + 1 < cycles:
                time.sleep(interval)
    finally:
        producer.close(timeout=10)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bootstrap", default="127.0.0.1:9092")
    parser.add_argument("--topic", required=True)
    parser.add_argument("--cycles", type=int, default=16)
    parser.add_argument("--interval", type=float, default=1.0)
    args = parser.parse_args()
    if args.cycles < 1 or args.interval < 0:
        parser.error("cycles en az 1 ve interval sıfır veya pozitif olmalıdır")
    run(args.bootstrap, args.topic, args.cycles, args.interval)
