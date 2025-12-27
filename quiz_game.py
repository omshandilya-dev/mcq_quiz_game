print("-"*140, "\nWelcom To The Quiz Game!!!")

game = input("Do you want to play the quiz game? yes/no: ")

if game.lower() != "yes":
    quit("___GAME OVER___")

score = 0

print("\nLet's play the game :)")


quiz_1 = input("\nWho created Python?\n\nA) Dennis Ritchie\nB) James Gosling\nC) Guido van Rossum\nD) Bjarne Stroustrup\n(Pick from A/B/C/D): ")
if quiz_1.lower() == "c":
    print("CORRECT")
    score += 1
else:
    print("INCORRECT")

quiz_2 = input("\nWhich python method removes and returns an arbitrary element from a non-empty set?\n\nA) discard()\nB) remove()\nC) pop()\nD)clear()\n(Pick from A/B/C/D): ")
if quiz_2.lower() == "c":
    print("CORRECT")
    score += 1
else:
    print("INCORRECT")

quiz_3 = input("\nWhich file mode allows reading and appending without truncating the file?\n\nA) 'r+'\nB) 'a+'\nC) 'w+'\nD) 'x+'\n(Pick from A/B/C/D): ")
if quiz_3.lower() == "b":
    print("CORRECT")
    score += 1
else:
    print("INCORRECT")

quiz_4 = input("\nWhat does file.closed return?\n\nA) File contents\nB) Whether the file was successfully opened\nC) True if the file is closed, otherwise False\nD) File mode\n(Pick from A/B/C/D): ")
if quiz_4.lower() == "c":
    print("CORRECT")
    score += 1
else:
    print("INCORRECT")

quiz_5 = input("\nIn OOP, what is the benefit of using encapsulation?\n\nA) Improved code organization\nB) Code reusability\nC) Enhanced code readability\nD) Increased system performance\n(Pick from A/B/C/D): ")
if quiz_5.lower() == "a":
    print("CORRECT")
    score += 1
else:
    print("INCORRECT")

print(f"_"*65, "\bGAME OVER", "_"*65, "\n\nYou got {score} question correct")
print("You scored", (score/5)*100, "\b%\n")