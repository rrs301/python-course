cart = []

while True:
    name = input("Item name (or quit): ").strip()
    if name.lower() == "quit":
        break
    if name == "":
        print("Please type a name.")
        continue
    price = float(input(f"Price of {name}: "))
    cart.append({"name": name, "price": price})
    print(f"Added {name}")

total = 0
print("--- Shopping list ---")
for index in range(len(cart)):
    item = cart[index]
    print(f"{index + 1}. {item['name']} - {item['price']:.2f}")
    total += item["price"]
print(f"Total: {total:.2f}")