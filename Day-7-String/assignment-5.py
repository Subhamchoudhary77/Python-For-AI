# Count the number of words without using split() or len().

text = "Python   is"

in_word = False
count_words = 0

for char in text:
    if char != " " and in_word == False:
        in_word = True
        count_words += 1
    elif char == " ":
        in_word = False    
print(count_words)        