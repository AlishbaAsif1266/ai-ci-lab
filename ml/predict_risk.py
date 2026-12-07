import os
import subprocess
import sys

import joblib
import pandas as pd

FEATURES = ["files_changed", "lines_changed", "deps_updated"]


def diff_features(base):
    try:
        out = subprocess.run(
            ["git", "diff", "--numstat", f"{base}...HEAD"],
            capture_output=True, text=True, check=True,
        ).stdout
    except Exception:
        return {"files_changed": 0, "lines_changed": 0, "deps_updated": 0}
    files = set()
    lines = 0
    deps = 0
    for line in out.strip().splitlines():
        if not line.strip():
            continue
        parts = line.split("\t")
        if len(parts) != 3:
            continue
        added, deleted, path = parts
        files.add(path)
        try:
            a = int(added) if added != "-" else 0
            d = int(deleted) if deleted != "-" else 0
        except ValueError:
            a, d = 0, 0
        lines += a + d
        if path == "requirements.txt":
            deps += a
    return {"files_changed": len(files), "lines_changed": lines, "deps_updated": deps}


feats = diff_features(sys.argv[1] if len(sys.argv) > 1 else "origin/main")

model = joblib.load("ml/model.joblib")
X = pd.DataFrame([feats], columns=FEATURES)
prob = float(model.predict_proba(X)[0][1])

if prob < 0.30:
    level = "LOW"
elif prob < 0.60:
    level = "MEDIUM"
else:
    level = "HIGH"

print(f"Build risk: {level} ({prob:.2f})")
print(f"Features: {feats}")

if hasattr(model, "coef_"):
    scores = model.coef_[0] * X.iloc[0].values
    ranked = sorted(zip(FEATURES, scores), key=lambda t: t[1], reverse=True)
    top2 = ranked[:2]
    for name, score in top2:
        print(f"- {name}: {score:.2f}")
else:
    top2 = []

with open("risk_comment.md", "w") as f:
    f.write(f"# Build risk: {level} ({prob:.2f})\n\n")
    f.write(f"Features: {feats}\n\n")
    for name, score in top2:
        f.write(f"- {name}: {score:.2f}\n")

with open("risk_level.txt", "w") as f:
    f.write(level)

github_output = os.environ.get("GITHUB_OUTPUT")
if github_output:
    with open(github_output, "a") as f:
        f.write(f"level={level}\n")