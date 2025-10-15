
import random

def splash():
    print( "" \
    "~~~~~~~~~~~~~~~~~~~~\n"
    "\n" \
    "     Biblathon\n" \
    "\n" \
    " A hit or miss game\n" \
    "\n" \
    "~~~~~~~~~~~~~~~~~~~~\n" 
    )

splash()
bullets = 5
OPEN = 0 
CLOSED = 1  

# Funktioner för att kolla status
def is_open(value):
    return value == OPEN


def is_closed(value):
    return value == CLOSED


# Skapa targets (alla öppna från början)
def new_targets():
    return [OPEN, OPEN, OPEN, OPEN, OPEN]


# Stäng ett target på en viss position 
def close_target(targets, position):
    targets[position] = CLOSED
    return targets 


# Räkna poäng
def points(targets):
    return targets.count(CLOSED)


def targets_to_string(targets):
    result = ""
    for t in targets:
        if t == OPEN:
            result += "0 "    
        else:
            result += "* "
    return result


def print_targets(targets):
    print("1 2 3 4 5")
    print("")
    print(targets_to_string(targets))
    return ""


def random_hit():
    check = True
    if (random.randint(0 , 1) == 0):
        check = False
    return check


def shoot(bullets, targets, position):
    if bullets == 0: 
        return "No bullets left"
    if random_hit():
        if is_open(targets[position]):
            close_target(targets, position)
            return "Hit on open target"
        elif is_closed(targets[position]):
            return "Hit on closed target"
    else:
        return "Miss"
    
def parse_target(string):
    if string in ["1", "2", "3", "4", "5"]:
        return int(string) - 1


def play():
    global bullets
    targets = new_targets()
    playing = True
    while playing:
        print(print_targets(targets))
        print("You have", bullets, "bullets left")
        print("You have", points(targets), "points")
        position = input("Choose target (1-5) or 'q' to quit: ")
        if position == "q":
            playing = False
        else:
            position = parse_target(position)
            if position is not None:
                result = shoot(bullets, targets, position)
                print(result)
                bullets -= 1
            else:
                print("Invalid input, please choose a number between 1 and 5 or 'q' to quit")
        if bullets == 0:
            playing = False
    print("Game over! You scored", points(targets), "points.")

play()

      
        
