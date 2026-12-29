a= 16
b = 24

x = min(a,b)

for i in range (x, 0, -1):
    if a%i==0 and b%i==0:
        break
print(i)