users = {"nisse":"apa", "stina":"t-rex", "bosse":"ko"}



def login():
    name = input("User: ") 
    if name in users:
        password = input("Password: ")
        if password == users[name]:
            print ("välkomen ", name)
        else:
            print ("Hacker alert! 911 is on its way")
            login()
    else: 
        print ("You dont now your own name???\n try again pussy")
        login()
login()
