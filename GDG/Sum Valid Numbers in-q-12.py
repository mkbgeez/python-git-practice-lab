total = 0

with open("numbers.txt", "r", encoding="utf-8") as file:
    for line in file:
        cleaned = line.strip()
        try:
            total += int(cleaned)
        except ValueError:
            continue

print(f"Sum = {total}")