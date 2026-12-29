# Given a list of numbers, create two separate lists: one containing even numbers and another containing odd numbers.

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Even numbers: [2, 4, 6, 8, 10]
# Odd numbers: [1, 3, 5, 7, 9]

num_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = []
odd_numbers = []

for i in num_list:
    if i % 2 == 0:
        even_numbers.append(i)
    else:
        odd_numbers.append(i)

print("Even numbers: ", even_numbers) 
print("Odd numbers: ", odd_numbers)   