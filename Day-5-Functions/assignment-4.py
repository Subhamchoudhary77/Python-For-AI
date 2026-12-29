# Create a function that accepts three numbers and returns the largest.

def find_largest_number(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
    
print(find_largest_number(10, 20, 30))    


# use shortcut: return max(a, b, c)