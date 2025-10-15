ducks = ["Huey", "Dewey ", "Louie "]

def add(prompt, string):
        new_string = input(prompt)
        string.append(new_string)
        return string

print(f"        ducks:{ducks}")
print()

ducks_alias = add("     Add a duck:", ducks)

print(f"        Ducks: {ducks}")
print(f"Alias of Ducks: {ducks_alias}")
print(print)

composers = ["Mozart", "Bach"]

print(f"        Composers: {composers}")
print()

add("Add a compser: ", composers)

print(f"        Composers: {composers}")
print()



