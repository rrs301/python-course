from datetime import date


def get_amount():
    while True:
        text = input("Amount: ").strip()
        if text.replace(".", "", 1).isdecimal() and float(text) > 0:
            return float(text)
        print("Type a number above 0, such as 250 or 99.50")


def get_date():
    while True:
        text = input("Date (YYYY-MM-DD, Enter for today): ").strip()
        if text == "":
            return date.today().isoformat()
        try:
            return date.fromisoformat(text).isoformat()
        except ValueError:
            print("Type a real date such as 2026-12-30, or press Enter for today")
