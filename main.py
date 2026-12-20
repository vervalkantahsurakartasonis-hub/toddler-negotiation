import os

os.makedirs("/output", exist_ok=True)
line = "Deal: I eat one broccoli tree, you read two stories, and bedtime moves to tomorrow-morning."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
