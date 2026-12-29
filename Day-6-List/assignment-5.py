# Given a list, create a new list containing only unique elements. Preserve the original order.
# Remove duplicates from a list

num_list = [1, 2, 2, 3, 4, 4, 5, 1]

unique_list = []

for i in num_list:
    if i not in unique_list:
        unique_list.append(i)

print(unique_list)
