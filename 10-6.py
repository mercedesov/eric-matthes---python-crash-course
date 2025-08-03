
try:
    num1 = input("Enter the first number: ")
    num2 = input("Enter the second number: ")
    result = int(num1) + int(num2)
except ValueError:
    print("Please enter valid numbers.")
else:
    print(f"The sum is {result}.")
