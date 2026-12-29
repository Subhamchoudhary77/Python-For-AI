# Create a function that accepts employee details using **kwargs and prints them.

# Requirements:
# - Function name: employee_details
# - Use **kwargs.
# - Accept multiple key-value pairs.
# - Iterate through the dictionary.
# - Print each key and its value.

def employee_details(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

print(employee_details(
    name= "Subham Choudhary",
    age = 28,
    role = "SDE 2"
))    