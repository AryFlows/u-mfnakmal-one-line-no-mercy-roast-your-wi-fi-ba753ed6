import os

# One brutal line: the betrayal is the timing, not the outage.
line = "My Wi-Fi never dies during ads, only the second my boss unmutes — it doesn't have outages, it has timing and a personal grudge."
assert 1 <= len(line) <= 180

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")
