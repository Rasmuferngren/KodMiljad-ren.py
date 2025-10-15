n = 0 
print(f"        n = {n}")

while True:
    s = input("Abort y/n? ")
    if s == "y":
        break
    elif s == "n":
        n = n + 1
        print(f" n = {n}")
    else:
        print(" Invalid option")
print()
print(f"While loop terminated at n = {n}")
        
