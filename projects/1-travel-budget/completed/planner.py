# Travel Budget Planner
# 1. Input: destination, travelers, days, budget, four prices
# 2. Process: flight, hotel, food, transport, total, per person
# 3. Output: summary and budget warning
destination = input("Destination: ").strip().title()
travelers = int(input("Number of travelers: "))
days = int(input("Number of days: "))
budget = float(input("Total budget ($): "))
flight_price = float(input("Flight price per person ($): "))
hotel_price = float(input("Hotel price per night, whole group ($): "))
food_price = float(input("Food per person per day ($): "))
transport_price = float(input("Transport per day, whole group ($): "))

# 2. Process
flight_cost = flight_price * travelers
hotel_cost = hotel_price * days  # one night for each day
food_cost = food_price * travelers * days
transport_cost = transport_price * days
total = flight_cost + hotel_cost + food_cost + transport_cost
per_person = total / travelers

# 3. Output
print()
print(f"=== Trip to {destination} ===")
print(f"Travelers: {travelers}, Days: {days}")
print(f"Flights:    ${flight_cost:,.2f}")
print(f"Hotel:      ${hotel_cost:,.2f}")
print(f"Food:       ${food_cost:,.2f}")
print(f"Transport:  ${transport_cost:,.2f}")
print(f"Total:      ${total:,.2f}")
print(f"Per person: ${per_person:,.2f}")

if total > budget:
    print(f"WARNING: Over budget by ${total - budget:,.2f}")
elif total >= budget * 0.9:
    print(f"CAREFUL: Near your limit. Only ${budget - total:,.2f} left.")
else:
    print(f"Within budget. ${budget - total:,.2f} left.")