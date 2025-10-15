



users = {"nisse":"apa", "bosse":"ko", "stina":"t-rex"}

def användare():    
    print()
    print("användare: \n")
    for i in users:
        print(f"        {i}")


def användare_lösen():
    print("användare och lösenord:")
    for i, p in users.items():
        print(f"        {i}) {p}" )


data = {"nisse":["luva", "vante"], "bosse":["spik", "skruv", "hammare"], "stina":["tidsmaskin"]}

def data_items():
    for i, p, in data.items():
        print(f"        {i}) {p}")

def hitta_person():
    if namn in data:
        print(f"        Data lagrat för {namn}: {data[namn]}")
    else:
        print("That aint a person bro. Stop lying. You like that guy from fight club")

användare()
print()
print()
användare_lösen()
print()
print()
print("användarinformation:")
data_items()
print()
namn = input("Slå upp användare: ")
hitta_person()