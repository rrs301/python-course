age = int(input("Your age: "))
tickets = int(input("How many tickets? "))
if age < 13:
    price = 5
elif age >= 13 and age < 60:
    price = 10
else:
    price = 7

total = price * tickets
is_group = tickets >= 5

if is_group:
    total = total * 0.9
    print("Group discount: 10% off")

if not is_group:
    print("Tip: buy 5 or more tickets for 10% off")

if age < 13 or age >= 60:
    print("Reduced ticket price applied")
print(f"Price per ticket: ${price}")
print(f"Total: ${total}")

cash = float(input("Cash paid: "))

if cash >= total:
    print(f"Change: ${cash - total}")
else:
    print("Not enough cash")