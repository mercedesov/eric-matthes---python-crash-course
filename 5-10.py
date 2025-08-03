
current_users = ['Alice', 'Bob', 'Charlie', 'david', 'Eve']
new_users = ['eve', 'Frank', 'George', 'ALICE', 'henry']

current_users_lower = [user.lower() for user in current_users]

for new_user in new_users:
    if new_user.lower() in current_users_lower:
        print(f"Username '{new_user}' is already taken. Please enter a new one.")
    else:
        print(f"Username '{new_user}' is available.")
