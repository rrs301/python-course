def format_money(amount):
    return f"${amount:,.2f}"

def add_tax(amount, rate=0.1):
    return amount + amount * rate

if __name__ == "__main__":
    print("Testing money.py")
    print(format_money(add_tax(100)))