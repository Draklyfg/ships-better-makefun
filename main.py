import os

TEXT = "Agents will ship better everyday apps by the end of 2027: they turn failed taps into overnight patches and retests, while human teams still schedule the meeting."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
