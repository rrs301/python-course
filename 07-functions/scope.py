tip_percent = 10

def show_tip(amount):
    tip = amount * tip_percent / 100
    return tip

tip = show_tip(1200)
print(tip)