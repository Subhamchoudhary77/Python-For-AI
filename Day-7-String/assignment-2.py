# Reverse a string without using slicing ([::-1]) or the reversed() function.

text = "Python for AI"

reversed_word = ""

for char in text:
    reversed_word = char + reversed_word

print(reversed_word)