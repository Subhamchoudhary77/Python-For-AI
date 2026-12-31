# Given a string, count how many vowels and consonants it contains.

vowels = 0
consonants = 0

text = input("Enter a string: ")

for char in text:
    if char.lower() in "aeiou":
        vowels = vowels + 1
    elif char.isalpha():
        consonants = consonants + 1    
print(f"Vowels: {vowels} Consonants: {consonants}")        