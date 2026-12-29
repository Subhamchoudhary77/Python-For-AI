# Take a number as input and determine whether it is prime.
# - Use for loop.
# - Use % modulus.
# - Use if.
# - Use break.
# - Remember: A prime number is greater than 1 and divisible only by 1 and itself.

num = int(input("Enter a number: "))

isPrime = True
if num <= 1:
    isPrime = False
else:     
    for i in range(2, num):
        if num % i == 0:
            isPrime = False
            break

if isPrime:
    print("It's a prime number")
else:
    print("Not a prime number")    