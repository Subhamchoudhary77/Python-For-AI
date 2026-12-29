# Given a list of numbers, find the second-largest distinct number without using sort(), sorted(), or max().
# numbers = [10, 45, 20, 89, 34, 89]
# Second largest number: 45

numbers = [10, 45, 20, 89, 34, 89]

largest = None
second_largest = None

for i in numbers:
    if largest is None or i > largest:
        second_largest = largest
        largest = i

    elif i != largest and (second_largest is None or i > second_largest):
        second_largest = i

if second_largest is None:
    print("No second-largest distinct number")
else:
    print("Second Largest number:", second_largest)        