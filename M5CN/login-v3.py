def menu(title, prompt, options): 
    print(title)   
    for i, p in options.items():
        print (f"        {i}){p}")
    inmatning=input(prompt)
    if inmatning in options:
        return inmatning
    else:
        print("Dumbass")
        menu(title, prompt, options)


def login(users):
    name = input("User: ") 
    password = input("Password: ")
    if name in users and password == users[name]:    
        print(f"Welcome {name}")
        return name
        
    else:
        options2 = {"r":"Try again", "q":"Quit"}
        opt2 = menu("What do you want to do?", "My choice: ", options2)
        print(f"You selected option {opt2}) {options2[opt2]}")
        if opt2 == "r":
            login(users)
        elif opt2 == "q":
            exit
        



users1 = {"nisse":"apa", "stina":"t-rex", "bosse":"ko"}
login(users1)

users2 = {"foo":"123", "bar":"hello", "foobar":"hello123"}
user2 = login(users2)
