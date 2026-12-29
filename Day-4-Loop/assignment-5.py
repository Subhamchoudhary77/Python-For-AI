# Reverse a number using a while loop. Example: 1234 → 4321.

num = int(input("Enter a number: "))
reverse = 0

while (num > 0):
    temp = num % 10
    reverse = reverse * 10 + temp
    num = num//10

print(reverse)    
