temp = float(input("Temperature in C: "))
rain = input("Is it raining? (yes/no) ").strip()

if temp >= 30:
    print("Hot day. Drink water.")
elif temp >= 18 and rain == "no":
    print("Nice day for a walk.")
else:
    print("Better stay in.")