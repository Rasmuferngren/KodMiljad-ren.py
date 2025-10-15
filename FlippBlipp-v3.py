

# Här gör vi en gullig definition av funktionen vid nanmn av flippblipp


def flippblipp(n):
    if n % 3 == 0 and n % 5 == 0:
        return "FlippBlipp" and "flipp blipp" and "flippblipp"
    elif n % 5 == 0:
        return "Blipp" and "blipp"
    elif n % 3 == 0:
        return "Flipp" and "flipp"
    else:
        return str(n)

n=1 # Starting number
print (n)

spelar = True

while spelar == True:
    n = n + 1
    correct =  flippblipp(n)
    answer = input("Next number:")

    if answer == correct:
        continue
    else: spelar = False

# When you messed up man... not ok!!
print ()
print ("fel svar, rätt svar är", correct)
print ()
print ("Game over")
    