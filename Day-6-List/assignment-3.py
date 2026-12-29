# Given a list of numbers, calculate the total sum and average without using built-in functions like sum().

num_list = [1,2,3,4,5]
total = 0
for num in num_list:
    total = total + num

num_of_element = len(num_list)   

average = total/num_of_element

print(total)
print(average)