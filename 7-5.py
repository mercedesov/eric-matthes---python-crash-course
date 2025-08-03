
while True:
    age_input = input("Enter your age (or type 'quit' to exit): ")
    if age_input.lower() == 'quit':
        break
    age = int(age_input)
    if age < 3:
        cost = 0
    elif 3 <= age <= 12:
        cost = 10
    else:
        cost = 15
    print(f"Your ticket cost is ${cost}.")
