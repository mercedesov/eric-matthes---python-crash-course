
sandwich_orders = ['pastrami', 'tuna', 'pastrami', 'ham', 'club', 'pastrami', 'veggie', 'chicken']
finished_sandwiches = []

print("Sorry, the deli has run out of pastrami.")

while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')

while sandwich_orders:
    sandwich = sandwich_orders.pop(0)
    print(f"I made your {sandwich} sandwich.")
    finished_sandwiches.append(sandwich)

print("\nSandwiches made:")
for sandwich in finished_sandwiches:
    print(sandwich)
