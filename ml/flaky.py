import pandas as pd

df = pd.read_csv("ml/test_runs.csv").sort_values(["test", "run"])

df["fail"] = (df["result"] == "fail").astype(int)


def count_flips(series):
    return int((series.diff().fillna(0) != 0).sum())


flips = df.groupby("test")["fail"].apply(count_flips)
counts = df.groupby("test").size()
rates = flips / (counts - 1)

for test, rate in rates.sort_values(ascending=False).items():
    print(f"{test}: {rate:.2f} ({flips[test]} flips)")

quarantined = rates[rates >= 0.20].index.tolist()
with open("quarantine.txt", "w") as f:
    for test in quarantined:
        f.write(test + "\n")

print("Quarantined:", quarantined)