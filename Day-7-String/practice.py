print(ord("A")) # give the ASCII number

print(chr(65))  # gives back the ASCII number to character


l = 5
b= 10
area = l*b

print("length= {} breadth = {} area = {}".format(l,b, area))
print(f"{l}, {b}, {area}") # f string concept


"shivank"

'shivank'

#"shivank'

"shivank's"

# 'shivank's'

'''shivank'''

"#$#&^"

ord("a")

ord("b")

ord("z")

ord("A")

ord("Z")

ord("0")

ord("9")

chr(65)

chr(97)

chr(23123)

# from typing import BinaryIO
# 56 -> binary
# 56 -> BinaryIO
# HTTP -> header -> segments -> metadata

"shivank " + "agrawal"

"shivank"*3

ord("a")

ord("A")

"A" > "a"

"aAaaaaaaaaa" > "aa"

ord("z")

ord("a")

"zebra" > "adfggjljfhgjkfhgkjhdfjkghdfjkghkjdfhg"

l = 5
b = 10
a = l*b

print("length = ", l, "breath = ", b, "and area = ", a)

print("Length = {}, breath = {}, and area = {}".format(l,b,a))

print(f"Length = {l}, breath = {b}, and area = {a}")

message = "Hello World!"
i = 0
while i < len(message):
  if i % 2 == 0:
    print(message[i], end = "")
  i += 1

a = "4 5 6 7 8 9".split(" ")

a

"4,5,6,7,8,9".split(",")

"this_is_shivank".split("_")

1,2,3,4 
print(..., end = "")

a = ['1','2','3','4','5']

"-".join(a)

str(45)

a = [1,2,3,4]
res = []
for i in a:
  res.append(str(i))

"this is shivank and shivank".find("shivank")

"this is shivank and shivank".replace("shivank","maniush")

"this is shivank and shivank".count("shivank")

"6".isdigit()

"shiva23".isdigit()

"s23".isalpha()

"shiank".isalpha()

#break : 8 24 am

"A".isupper()

"a".islower()

"shivank".upper()

#Take a string input from the user and reverse that string.
a = "shivank"

a[::-1]

def check_palindrome(a):
  a = a.lower()
  if a == a[::-1]:
    print("true")
  else:
    print("false")

check_palindrome("Naman")

ord("n")

message = "Hello World!"
print(message.replace("o", "e"))

message = "Hello World!"
print(message.find("o"))

a = 3

id(a)

a = 4

id(a)

b = [1,2,3]

id(b)

b.append(4)

id(b)

# list, set, dict : mutable
# rest all are immutable

a = "shivank"

id(a)

a = "rajat"

id(a)

a = "shivank"

a[0] = "H"

b = [1,2,3,4]

b[0] = 100

map, filter

