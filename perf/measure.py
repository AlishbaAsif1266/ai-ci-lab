import json
import sys
import time

from app.orders import parse_orders

SAMPLE = [f"{i},item{i},{i % 5 + 1},{i * 0.5 + 1}" for i in range(5000)]

times = []
for _ in range(200):
    start = time.perf_counter()
    parse_orders(SAMPLE)
    end = time.perf_counter()
    times.append((end - start) * 1000)

times.sort()
p95 = times[int(0.95 * 200) - 1]

with open(sys.argv[1], "w") as f:
    json.dump({"p95_ms": p95}, f)

print(f"p95_ms: {p95:.2f}")