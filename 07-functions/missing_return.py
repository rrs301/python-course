def add_tip(amount):
    total = amount + amount * 10 / 100
    return total

result = add_tip(1200)
print(result)