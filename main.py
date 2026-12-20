import os

LINE = "I snoozed three birthday reminders with the confidence of a man who'd already bought your gift. I had not bought your gift."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
