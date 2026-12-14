
import random

print("===== TREASURE HUNT =====")
print("Find the hidden treasure!")
print("You have 5 chances.")

treasure = random.randint(1, 20)
attempts = 5

while attempts > 0:
    guess = int(input("\nGuess a number (1-20): "))

    if guess == treasure:
        print("CONGRATULATIONS!")
        print("You found the treasure!")
        break

    elif guess < treasure:
        print("Go higher!")

    else:
        print("Go lower!")

    attempts -= 1
    print("Chances left:", attempts)

if attempts == 0:
    print("\nGAME OVER!")
    print("The treasure was hidden at:", treasure)

print("Thanks for playing!")
