
import random

while True:
    # Generate two random numbers between 1 and 6
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)

    # Display dice results
    print("Dice 1:", dice1)
    print("Dice 2:", dice2)

    print("Total:", dice1 + dice2)

    # Ask user to roll again
    choice = input("Would you like to roll again? (yes/no): ").lower()

    if choice != "yes":
        print("Thanks for playing!")
        break
