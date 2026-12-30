# Ask three questions
name = input("What is your name? ")
city = input("Which city do you live in? ")
hobby = input("What is your favorite hobby? ")

# Clean the answers
name = name.strip().title()
city = city.strip().title()
hobby = hobby.strip().title()

# Print the profile card
print("====================")
print(f"Name:  {name}")
print(f"City:  {city}")
print(f"Hobby: {hobby}")
print("====================")