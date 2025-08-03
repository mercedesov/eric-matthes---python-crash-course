
favorite_places = {
    'alice': ['paris', 'kyoto', 'rome'],
    'bob': ['new york', 'berlin'],
    'carol': ['sydney']
}

for name, places in favorite_places.items():
    print(f"{name.title()}'s favorite places:")
    for place in places:
        print(f"- {place.title()}")
    print()
