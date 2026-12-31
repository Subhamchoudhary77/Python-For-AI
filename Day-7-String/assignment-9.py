# Check whether two strings are anagrams.

str1 = "listen"
str2 = "silent"

freq1 = {}
freq2 = {}

for char in str1:
    if char in freq1:
        freq1[char] += 1
    else:
        freq1[char] = 1

    
for char in str2:
    if char in freq2:
        freq2[char] += 1
    else:
        freq2[char] = 1

if freq1 == freq2:
    print("Anagram")
else:
    print("Not Anagram")            
