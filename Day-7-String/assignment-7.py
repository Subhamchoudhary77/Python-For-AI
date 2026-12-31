# Count how many times each character appears in a string using a dictionary.

text = "programming"
freq = {}

for char in text:
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1    

print(freq)         