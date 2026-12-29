with open("log.txt", "a", encoding="utf-8") as file:
    file.write("User logged in\n")

with open("log.txt", "r", encoding="utf-8") as file:
    print(file.read())