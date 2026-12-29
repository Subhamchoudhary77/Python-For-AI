# Count occurrences of an element

# numbers = [1, 2, 3, 2, 4, 2, 5, 1]
# target = 2
# Number 2 occurs 3 times

# - Use a for loop.
# - Use an if condition.
# - Use a counter variable.
# - Don't use count().

numbers = [1, 2, 3, 2, 4, 2, 5, 1]
target = 2

count = 0

for i in numbers:
    if i == target:
        count = count + 1

print(f"Number {target} occurs {count} times")        



