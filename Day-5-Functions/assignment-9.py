# Create a function that accepts a string and returns its reverse.

def reverse_string(word):
    reverse_word = ""

    for char in word:
        reverse_word = char + reverse_word

    return reverse_word

print(reverse_string("Python is a Programming Language"))    