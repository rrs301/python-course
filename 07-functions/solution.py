def apply_discount(price, percent=10):
    return price - price * percent / 100

def add_tax(price, percent=5):
    return price + price * percent / 100

lower_price = apply_discount(2000)
to_pay = add_tax(lower_price)
print(f"Pay: {to_pay:.2f}")