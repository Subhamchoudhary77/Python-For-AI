# Set membership and modification
users = {101, 102, 103, 104, 105}

# 1. Check whether user 103 exists.
if 103 in users:
    print("103 exist")
else:
    print("103 not exist")    
# 2. Add user 106.
users.add(106)
# 3. Remove user 102.
users.remove(102)

# 4. Try to discard user 999 without causing an error.
users.discard(999)

# 5. Print the final set.
print(users)
