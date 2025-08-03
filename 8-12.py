
def make_sandwich(*items):
    print("Making a sandwich with:")
    for item in items:
        print(f"- {item}")
    print()

make_sandwich('ham', 'cheese')
make_sandwich('turkey', 'lettuce', 'tomato')
make_sandwich('peanut butter', 'jelly', 'banana', 'honey')
