# Tuple Methods

numbers = (10, 20, 30, 20, 40, 20, 50, 60)

# Complete these tasks:

# 1. Count how many times 20 appears.
print(numbers.count(20))


# 2. Find the index of the first occurrence of 40.
print(numbers.index(40))


# 3. Check whether 60 exists in the tuple.
found = False

for i in numbers:
    if i == 60:
        found = True
        break
   
if found:
    print("60 exist in the tuple")   
else :
    print("60 doesn't exist in the tuple")   

# Simple Solution
if 60 in numbers:
    print("60 exist in the tuple")   
else:
    print("60 doesn't exist in the tuple")    


# 4. Find the length of the tuple.
print(len(numbers))