# Create a function that accepts any number of arguments and returns their sum.

# Requirements:
# - Function name: calculate_sum
# - Use *args.
# - Accept any number of numbers.
# - Return their total.

def calculate_sum(*args):
    total = 0

    for i in args: # args = (1,2,3,4,5)
        total = total + i
    return total

print(calculate_sum(10,20))       
print(calculate_sum(10,20,30))    
print(calculate_sum(1,2,3,4,5))   