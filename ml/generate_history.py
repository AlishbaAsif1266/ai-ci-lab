import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 600
df = pd.DataFrame({
    "files_changed": rng.integers(1, 40, n),
    "lines_changed": rng.integers(5, 1500, n),
    "deps_updated": rng.integers(0, 8, n),
})

score = (
    0.04 * df["files_changed"]
    + 0.0015 * df["lines_changed"]
    + 0.25 * df["deps_updated"]
    - 3.2
    + rng.normal(0, 0.5, n)
)
prob = 1 / (1 + np.exp(-score))
df["failed"] = (rng.random(n) < prob).astype(int)
df.to_csv("ml/build_history.csv", index=False)

tests = {
    "test_parse_orders": 0.0,
    "test_order_total": 0.0,
    "test_bad_line_raises": 0.05,
    "test_flaky_one": 0.35,
    "test_flaky_two": 0.45,
}
rows = []
for test, fail_p in tests.items():
    for run in range(1, 21):
        result = "fail" if rng.random() < fail_p else "pass"
        rows.append({"test": test, "run": run, "result": result})

pd.DataFrame(rows).to_csv("ml/test_runs.csv", index=False)
print("done")
print(df["failed"].mean())