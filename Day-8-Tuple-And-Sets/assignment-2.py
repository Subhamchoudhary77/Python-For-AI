# Tuple Unpacking

employee = ("Rahul", 28, "Golang Developer", 75000)

# Complete these tasks:
# 1. Unpack the tuple into four variables:
   # - name
   # - age
   # - designation
   # - salary

name, age, designation, salary = employee

# 2. Print each variable separately.
print(name, age, designation, salary)

# 3. Print the following sentence using an f-string:
print(f"{name} is {age} years old and works as a {designation} with a salary of {salary}.")