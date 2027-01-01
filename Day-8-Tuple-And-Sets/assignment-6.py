# You have two lists representing users registered in two different systems.

system_a = [101, 102, 103, 104, 105, 106]
system_b = [104, 105, 106, 107, 108, 109]

# 1. Convert both lists into sets.
new_set_1 = set(system_a)
new_set_2 = set(system_b)

# 2. Find users common to both systems.
common_user = new_set_1 & new_set_2

# 3. Find users present only in System A.
system_a_user = new_set_1 - new_set_2

# 4. Find users present only in System B.
system_b_user = new_set_2 - new_set_1

# 5. Print all three results.
print(common_user)
print(system_a_user)
print(system_b_user)
