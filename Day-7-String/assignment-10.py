# Find the longest word in a sentence without using split()

# Longest word: development
# Length: 11

text = "Python is useful for AI development"

current_word = ""
longest_word = ""

for char in text:
    if char != " ":
        current_word = current_word + char
    else:
        if len(current_word)> len(longest_word):
            longest_word = current_word
        current_word = ""
# Check the last word
if len(current_word) > len(longest_word):
    longest_word = current_word        

print(f"Longest Word: {longest_word} Length: {len(longest_word)}")            