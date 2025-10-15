


def login(users):
    name = input("User: ") 
    password = input("Password: ")
    if name in users and password == users[name]:    
        return name
        
    else: 
        print ("Hacker alert! 911 is on its way")
        login(users)

users1 = {"nisse":"apa", "stina":"t-rex", "bosse":"ko"}
user1 = login(users1)
print(f"Welcome {user1}")

users2 = {"foo":"123", "bar":"hello", "foobar":"hello123"}
user2 = login(users2)
print(f"Welcome {user2}")