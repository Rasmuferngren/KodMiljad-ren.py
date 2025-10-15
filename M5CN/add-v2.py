ducks = ["Huey", "Dewey ", "Louie "]

def add(prompt, string):
        new_string = input(prompt)
        string.append(new_string)
        return string

print(f"           ducks:{ducks}")
print()

ducks_alias = add("     Add a duck:", ducks)

print()
print(f"         Ducks: {ducks}")
print()
print(f"Alias of Ducks: {ducks_alias}")
print()

ducks_alias = add("     Add another duck:", ducks)

print()
print(f"         Ducks: {ducks}")
print()
print(f"Alias of Ducks: {ducks_alias}")
print()

composers = ["Mozart", "Bach"]

print(f"         Composers: {composers}")
print()

add("Add a compser: ", composers)

print(f"   Composers: {composers}")
print()

