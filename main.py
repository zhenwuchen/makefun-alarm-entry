import os

ENTRY = "Five more minutes, I whisper, knowing full well I'm negotiating with a machine that always wins."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
