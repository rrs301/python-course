count = 0
total = 0

while True:
    number = int(input("Number (0 to stop): "))
    if number == 0:
        break
    count += 1
    total += number

print(f"You typed {count} numbers. Total: {total}")