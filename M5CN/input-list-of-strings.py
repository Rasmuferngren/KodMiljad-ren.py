def view(description, strings):
    print(description)
    for i, string in enumerate(strings, start = 1):
        print(f"        {i}) {string}")

def add(prompt, string):
        new_string = input(prompt)
        string.append(new_string)
        return string


n = int(input("Enter a number:"))

print(f"n = {n}")

strings = []

for _ in range (n): 
    add("Lägg till en sträng: ", strings)

description = f"du har matat in följande {n} strängar"

view(description, strings)



