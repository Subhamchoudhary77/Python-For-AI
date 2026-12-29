# Print the multiplication tables from 1 to 5 using nested loops.

for i in range (1, 6):
    print(f"Table of {i}")
    for j in range (1, 11):
        print(f"{i} * {j} = {i * j}")