
rex = {
    'animal': 'dog',
    'owner': 'Alice'
}

whiskers = {
    'animal': 'cat',
    'owner': 'Bob'
}

goldie = {
    'animal': 'fish',
    'owner': 'Carol'
}

bella = {
    'animal': 'parrot',
    'owner': 'Dave'
}

pets = [rex, whiskers, goldie, bella]

for pet in pets:
    for key, value in pet.items():
        print(f"{key}: {value}")
    print()
