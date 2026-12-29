# Given a list of numbers, find the largest and smallest values.

# or use min(num_list) max(num_list)

num_list = [10, 20, 30, 40, 50]

smallest = num_list[0]
largest = num_list[0]

for i in num_list:
    if i < smallest:
        smallest = i
    if i > largest:
        largest = i

print("Smallest: ", smallest)
print("Largest: ", largest)            