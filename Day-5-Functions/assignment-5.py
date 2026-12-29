# Create a function that calculates the factorial of a number using a for loop.

# Requirements:
# - Function name: factorial
# - Accept one parameter.
# - Use a for loop.
# - Use return.
# - Handle 0! = 1.
# - Reject negative numbers.

def calculate_factorial(num):
    ''' Logic to find factorial number '''
    fact = 1
    if num < 0:
        return "Please provide positive number"
    elif num <= 1:
        return 1
    else:
        for i in range(1, num+1):
            fact = fact * i
        return fact
num = int(input("Enter a number: ")) 
print(calculate_factorial(num))       

