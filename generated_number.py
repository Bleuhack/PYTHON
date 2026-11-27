
import random

low = int(input("Lowest number: "))
high = int(input("Highest number: "))
tries = int(input("How many tries? "))

number = random.randint(low, high)

while tries > 0:
    guess = int(input("Your guess: "))
    tries = tries - 1

    if guess < number:
        print("Too low!")
    elif guess > number:
        print("Too high!")
    else:
        print("You win!")
        break

    if tries == 0:
        print("You lost! The number was", number)
