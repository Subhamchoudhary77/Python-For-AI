# You receive a list containing duplicate numbers.
# Find Unique Elements

numbers = [5, 5, 10, 20, 20, 30, 40, 40]
freq = {}
unique = []

for num in numbers:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] =1

for num in numbers:
    if freq[num] == 1:
        unique.append(num)

print(unique)        
