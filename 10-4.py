
while True:
    name = input("Enter your name (or 'quit' to exit): ")
    if name.lower() == 'quit':
        break
    print(f"Hello, {name}!")
    with open('guest_book.txt', 'a') as file:
        file.write(f"{name} visited.\n")
