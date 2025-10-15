# När jag skapar spelet ska jag försöka göra det via att skapa massor av funktioner.

#Hur funkar spelet? 


def splash():
    print ("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n" \
    "\n"
    "\n" 
    "                     Battleships\n"
    "\n")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

splash()




        # STEG 1
# Vi har först en setup phase. Då kommer varje spelare få 3 formationer på båtar på en 8*8 grid. 


# Dictionary
WATER = 0
HIDDEN_SHIP = 1
HIT_SHIP = 2

def is_water(value):
    return value == WATER

def is_HIDDENship(value):
    return value == HIDDEN_SHIP

def is_HITship(value):
    return value == HIT_SHIP

def hit_ship(board, position):
    board[position] = HIT_SHIP
    return board

def shoot(board, position):
    if board[position] == HIDDEN_SHIP:
        return HIT_SHIP
    elif board[position] == WATER:
        return WATER
    else: board[position] == HIT_SHIP
    print ("Dumbass. You shot here already")

def board_to_string(body):
    result = ""
    for row in body:
        for i in row:
            if i == WATER or i == HIDDEN_SHIP:
                result += "~ "
            else:
                result += "0 "
            
    return result

def print_board(body):
    print(board_to_string(body))

def board():
    size=5
    for i in range (size, size):
        board=[]
        board.append([])


       
    


# Vad har jag gjort hittils? 
# Jag har skapat tre globala variablar, vatten, gömt skepp och hittat skepp. 
# Jag har också defenirat funktioner för att skapa vatten, gömt skepp och hittat skepp. 



def login():
    Inloggning = True
    while Inloggning:
        print("Time to log in shitters")
        player_1 = input("What yo name: ")
        player_2 = input("What yo name too: ")
        return player_2, player_1
    
def 








# Första spelare sätter sina båtar och sen byts det till andra spelaren. 

        # STEG 2
# Nu börjar match fasen. Spelare 1 får börja med att skjuta. 
# Då ska vi ha en funktion som kollar om spelaren träffade eller missade. 
#Vi behöver också en funktion som kollar om spelaren skjuter på ett ställe den redan har skjutit på