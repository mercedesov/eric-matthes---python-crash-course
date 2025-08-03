
import json
import os

filename = "favorite_number.json"

if os.path.exists(filename):
    with open(filename) as f:
        number = json.load(f)
        print(f"I know your favorite number! It's {number}")
else:
    number = input("What is your favorite number? ")
    with open(filename, "w") as f:
        json.dump(number, f)
    print("Got it. I'll remember your favorite number.")
