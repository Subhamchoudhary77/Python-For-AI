# Merge two lists into a third list without using extend() or the + operator.

# list1 = [10, 20, 30]
# list2 = [40, 50, 60]
# Merged list: [10, 20, 30, 40, 50, 60]

list1 = [10, 20, 30]
list2 = [40, 50, 60]

merge_list = []

for i in list1:
    merge_list.append(i)
for j in list2:
    merge_list.append(j)    

print(f"Merge List: {merge_list}")        