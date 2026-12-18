import os
ENTRY = "Day 3 update: the five-minute task is 94% done, has spawned sub-tasks with sub-tasks, and I now refer to your original request as 'the early days.'"
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
