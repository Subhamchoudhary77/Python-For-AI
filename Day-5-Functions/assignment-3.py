# Create a function that checks whether a number is even or odd.

def check_even_odd(num):
    if num <=1:
        return ("Take number more than 1")
    if num % 2 == 0:
        return ("It's a even number")
    else:
        return ("It's an odd number")        

num = int(input("Enter a number: "))
print(check_even_odd(num))        