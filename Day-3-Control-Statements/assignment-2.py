# Next: Assignment 2 – Grade calculator
# Take marks as input and print the grade:
# Marks	Grade
# 90–100 A
# 75–89	B
# 60–74	C
# 40–59	D
# Below 40	Fail
# Also handle invalid marks (below 0 or above 100).

marks = int(input("Enter Marks: "))
if marks < 0 or marks > 100:
    print("invalid marks")
elif marks >= 90 and marks <=100:
    print("A")
elif marks >= 75 and marks <=89:   
    print("B") 
elif marks >= 60 and marks <=74:   
    print("C")
elif marks >= 40 and marks <=59:   
    print("D")  
elif marks < 40:
    print("Fail")   