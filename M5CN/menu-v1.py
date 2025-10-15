options = {"a":"Add item", "l":"List items", "q":"Log out"}

for i, p in options.items():
    print (f"        {i}){p}")

def try_again():
    action = input("Option: ")
    if action in options:
        print(f"        You selected option {action}: {options[action]}")
    else:
        try_again()

try_again()