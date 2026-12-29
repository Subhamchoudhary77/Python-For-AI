matrix_list = [[10, 20, 30, 6],
                 [40, 50, 60, 7],
                 [70, 80, 90, 8]]

# output: rows_sum = [66, 157, 248]
        # column_sum = [120, 150, 180, 21]

rows_sum = []
column_sum = []

for i in matrix_list:
    row_sum = 0
    for j in i:
        row_sum = row_sum + j
    rows_sum.append(row_sum)    

for m in range(len(matrix_list[0])):
    total = 0
    for n in range(len(matrix_list)):
        total = total + matrix_list[n][m]
    column_sum.append(total)    


print(rows_sum)    
print(column_sum)
