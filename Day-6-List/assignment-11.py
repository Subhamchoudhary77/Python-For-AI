# Rotate the list by 1 element

num = [1, 2, 3, 4, 5]
# output = [5, 1, 2,, 3, 4]

last = num[-1]
elements = num[:len(num)-1]
# elements.extend(last)
result = [last] + elements
print(result)

# use remove to remove second occured element
new_list = [1,2,3,4,5,4,6]

first_index = new_list.index(4) 
print(first_index)
second_index = new_list.index(4, first_index+1)
print(second_index)

new_list.pop(second_index)
print(new_list)


# get 3*3 matrix from user 

rows = int(input("Enter the row number: "))
column = int(input("Enter the column number: "))
matrix_list = []

for i in range(rows):
    inner_list = []
    for j in range(column):
        inner_list.append(int(input()))
    matrix_list.append(inner_list)

print(matrix_list, end=" ")



