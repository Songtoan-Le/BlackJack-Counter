# random libray
import random

# time library
import time

# real count
actualCounter = 0

# player count
playerCounter = 0

# boolean to start the game
blackjack = True

print("BlackJack Counting Cards \n")

while blackjack:

    # card list P = Player, D = Dealer
    PcardList = (2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K", "A")
    DcardList = (2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K", "A")

    # choice method - generate 2 random card from 2 to A 
    Pcards = random.choices(PcardList, k = 2)
    Dcards = random.choices(DcardList, k = 2)

    # loop card in PcardList (random card list) - calculate count
    for card in Pcards + Dcards:
        if card in (2, 3, 4, 5, 6):
            actualCounter += 1

        elif card in (10, "J", "Q", "K", "A"):
            actualCounter -= 1

    # print 2 random cards
    print("Displaying your cards", Pcards)
    print()
    print("Displaying dealers cards", Dcards)
    print()

    # generate a random time from 1 to 5 seconds
    time.sleep(random.uniform(1,5))

    # clear the terminal
    print("\033[2J\033[3J\033[H", end="", flush=True)
    
    playerCounter = int(input("What is the count? \n"))

    # checking if player count match real count
    if actualCounter == playerCounter:
        print("Keep it up!")

    else:
        print("Wrong Count! \n")
        print("The count is:", actualCounter)
        print()

    # ask player if they want to keep playing
    game = input("Yes (Y) or No (N)")

    if game.upper() == "N":
        blackjack = False