


def try_againv2():
    attempt = input("make a guess: ")
    while attempt != "holy":
        print("incorrect")
        try_againv2()
        break
    if attempt == "holy":
        print("correct")

def try_again():
    attempt = input("make a guess: ")
    if attempt == "yes":
        print("correct")
    else:
        print ("incorrect")
        try_again()


def secrets():
    max_guesses = 5
    secret = "snake"
    print(f"you have {max_guesses} guesses")
    for i in range(1, max_guesses + 1):
        attempt = input(f"Guess {i}: ")
        if attempt == "snake":
            print("well done!")
            break
        elif i == max_guesses:
            print("game over")

secrets()