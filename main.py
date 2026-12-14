import os

LINE = "Sorry, I opened it at 9 and changed the font size three times so it felt like I'd started; by the time I actually started, there wasn't time left to do it properly."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
