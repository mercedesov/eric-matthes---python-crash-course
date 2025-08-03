
while True:
    reason = input("Why do you like programming? (Type 'quit' to stop): ")
    if reason.lower() == 'quit':
        break
    with open('programming_reasons.txt', 'a') as file:
        file.write(reason + '\n')
