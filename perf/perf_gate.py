import json
import sys

with open("perf/baseline.json") as f:
    baseline = json.load(f)["p95_ms"]

with open("perf/current.json") as f:
    current = json.load(f)["p95_ms"]

print(f"Baseline p95: {baseline:.2f} ms")
print(f"Current p95: {current:.2f} ms")

if current > baseline * 1.10:
    print("Performance gate FAILED: current is more than 10% worse than baseline")
    sys.exit(1)
else:
    print("Performance OK")