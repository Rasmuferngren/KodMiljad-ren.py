n = int(input("Enter a number:"))

def flippblipp(n):
    if n % 3 == 0 and n % 5 == 0:
        return "FLippBlipp"
    elif n % 5 == 0:
        return "Blipp"
    elif n % 3 == 0:
        return "Flipp"
    else:
        return str(n)

print(flippblipp(n))

for i in range(1, n + 1):
    print(flippblipp(i))