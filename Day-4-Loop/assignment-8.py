# Keep accepting numbers until the user enters 0, then print their total.

sum = 0
while True:
    num = int(input("Enter a number: "))
    if num == 0:
        break
    else:
        sum = sum + num
print(sum)        
    