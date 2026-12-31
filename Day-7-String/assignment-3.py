# Problem: Check whether a given string is a palindrome.

text = input("Enter a string: ")

reversed_word = ""

for char in text:
    reversed_word = char + reversed_word

if reversed_word == text:
    print("Palindrome") 
else:
    print("Not Palindrome")       