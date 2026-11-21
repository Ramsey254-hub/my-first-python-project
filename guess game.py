# simple  number guessing game
# The program picks a random integer between 1 and 100 and prompts the user 
# To guess it untill they get it right

import random

# pick a random number to guess(inclusive range 1---100)
number=random.randint(1,100)
while True:
    # prompt the user to guess the number
    guess=int(input("Guess a number between 1 and 100: "))
    
    # check if the guess is correct
    if guess==number:
        print("Congratulations! You guessed the number!")
        break
    elif guess<number:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")