a = 6
b = 8

x = max(a, b)

while True:
    if x % a == 0 and x % b == 0:
        print(x)
        break
    x = x+ 1