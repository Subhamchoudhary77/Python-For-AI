# users = [
    # {"id": 1, "name": "Rahul", "active": True},
    # {"id": 2, "name": "Amit", "active": False},
    # {"id": 3, "name": "Subham", "active": True},
    # {"id": 4, "name": "Priya", "active": False},
    #{"id": 5, "name": "Raj", "active": True}
#]

# Your task is to create a new list containing only active users.
# Requirements
# 1. Create an empty active_users list.
# 2. Iterate through the users list.
# 3. Check whether each user's active value is True.
# 4. Append active users to the new list.
# 5. Don't use list comprehension or filter().

# Active Users:

# {'id': 1, 'name': 'Rahul', 'active': True}
# {'id': 3, 'name': 'Subham', 'active': True}
# {'id': 5, 'name': 'Raj', 'active': True}

users = [
    {"id": 1, "name": "Rahul", "active": True},
    {"id": 2, "name": "Amit", "active": False},
    {"id": 3, "name": "Subham", "active": True},
    {"id": 4, "name": "Priya", "active": False},
    {"id": 5, "name": "Raj", "active": True}
]

active_users = []

for user in users:
    if user["active"]:
        active_users.append(user)

print(active_users)        