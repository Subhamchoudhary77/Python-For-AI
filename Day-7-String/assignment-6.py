# Remove all spaces from a string without using replace().

text = "Python is useful for AI"
new_text = ""

for char in text:
    if char == " ":
        continue

    new_text = new_text + char

print(new_text)        