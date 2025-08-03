
while True:
    print("Enter two numbers to add (or 'q' to quit).")
    num1 = input("First number: ")
    if num1 == 'q':
        break
    num2 = input("Second number: ")
    if num2 == 'q':
        break

    try:
        result = int(num1) + int(num2)
    except ValueError:
        print("Invalid input. Please enter numbers only.")
    else:
        print(f"The sum is {result}.")
