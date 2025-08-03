
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python'
}

people_to_poll = ['jen', 'sarah', 'alex', 'maria', 'phil']

for person in people_to_poll:
    if person in favorite_languages:
        print(f"Thank you for responding, {person.title()}.")
    else:
        print(f"{person.title()}, please take the poll.")
