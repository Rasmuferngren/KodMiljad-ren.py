names   = ["nisse", "stina", "bosse", "mimmi"]
animals = ["giraff", "myrslok", "tapir"]

def view(description, strings):
    print(description)
    for i, string in enumerate(strings, start = 1):
        print(f"        {i}) {string}")
    
    print()

    return
view("  Lista med namn", names)
print()
view("  Lista med djur", animals)

