try:
    with open("message.txt", "r", encoding="utf-8") as file:
        content = file.read()
    print(content.upper())
except FileNotFoundError:
    print("Error: message.txt was not found.")