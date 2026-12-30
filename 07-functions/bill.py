def calculate_tip(amount, percent=10):
    tip = amount * percent / 100
    return tip

def split_bill(total, people):
    share = total / people
    return share

def show_summary(amount, tip, share):
    print("--- Bill Summary ---")
    print(f"Bill: {amount:.2f}")
    print(f"Tip: {tip:.2f}")
    print(f"Total: {amount + tip:.2f}")
    print(f"Each person: {share:.2f}")

amount = float(input("Bill amount: "))
people = int(input("Number of people: "))
tip = calculate_tip(amount)
share = split_bill(amount + tip, people)
show_summary(amount, tip, share)