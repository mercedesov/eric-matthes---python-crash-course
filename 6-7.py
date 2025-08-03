
person1 = {
    'first_name': 'Andy',
    'last_name': 'Noir',
    'age': 30,
    'city': 'New York'
}

person2 = {
    'first_name': 'Alice',
    'last_name': 'Green',
    'age': 25,
    'city': 'London'
}

person3 = {
    'first_name': 'Bob',
    'last_name': 'White',
    'age': 40,
    'city': 'Paris'
}

people = [person1, person2, person3]

for person in people:
    for key, value in person.items():
        print(f"{key}: {value}")
    print()
