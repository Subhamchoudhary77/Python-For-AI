# Find the first character in a string that appears exactly once.

text = "programming"

freq = {}

for char in text:
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1
found = False

for char in text:
    if freq[char] == 1:
        print("first non-repeating character is: ", char)
        found = True
        break
if  not found:
    print("There is no non-repeating character exist")
    