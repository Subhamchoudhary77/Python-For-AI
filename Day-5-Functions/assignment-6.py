# Create a function that checks whether a number is prime.

# Requirements:
# - Function name: is_prime
# - Accept one parameter.
# - Use a for loop.
# - Use % modulus.
# - Use break.
# - Use return.
# - Numbers less than or equal to 1 are not prime.

def is_prime(num):
    isPrime = True
    if num <= 1:
        isPrime = False
        return isPrime
    else:
        for i in range(2, num):
            if num % i == 0:
                isPrime = False
                break
            
    return isPrime        
            
num = int(input("Enter a number: "))
result = is_prime(num)

if result:
    print("Prime Number")
else:
    print("Not a Prime Number")    