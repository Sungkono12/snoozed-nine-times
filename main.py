import os
line = "I did ring at 7 — you snoozed me nine times, threw me at the wall, and somehow I'm the one with commitment issues?"
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
