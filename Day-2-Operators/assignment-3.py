#Assignment 3: Eligibility checker

#An employee can access a system only if:
#- Age is greater than or equal to 18.
#- Employee is authenticated.
#- Employee has access permission.
#Implement this using logical operators.

age = int(input("Enter Age: "))
isAuthenticated = True
hasAccess = True
if age >= 18 and isAuthenticated and hasAccess:
    print("Employee is authenticated & Employee has access permission")