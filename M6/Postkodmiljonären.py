# Jag ska fixa 
# 1. Titel

# Först en funktion för titeln. 


def splash_title():
    print ("\n"
           "\n"
           "\n")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n" \
    "\n"
    "\n"
    "\n"
    "\n"
    "                           Välkommen till KodMiljadären!"
    "\n"
    "\n"
    "\n"
    "\n")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

splash_title()


# Sedan en funktion för login: 

def login(player):
    player = input(f"Choose your name {player}: ")
    print()
    print(f"welcome {player}")
    return player

player1 = login("player 1")
print(f"{player1}")

player2 = login("player 2")
print(f"{player2}")



# Sedan en funktion för att fråga som spelaren vill spela

def start_game():
    print()
    gamestate = input("Do you want to start the game? : y / n : ")
    if gamestate == "y":
        print()
        print("Start game function or the next function")
        print()
    elif gamestate == "n":
        print()
        print("Game is closing")
        print()
        exit
    else:
        start_game()


# Sist en funktion där spelaren får bestämma svårhetsgrad

def choose_difficulty():
    options = {"3" : "Easy : 3 bonus lives", "2": "Medium : 2 bonus lives", "1" : "Hard : Only 1 life"}
    for i, p in options.items():
        print (f"       {i}) {p}")
    difficulty = input ("Choose a difficulty: ")
    if difficulty == "1":
        return 1
    elif difficulty == "2":
        return 2
    elif difficulty == "3":
        return 3
    else:
        choose_difficulty()


player_lives = choose_difficulty()


choose_difficulty()