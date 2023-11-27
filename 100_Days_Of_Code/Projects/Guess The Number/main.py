import art
import random


def guess_the_number_the_game():
    random_number = random.randint(1, 100)
    print(art.logo)
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")

    # Select a difficulty mode and a number of lives you get
    print("")
    mode = input("Would you like to play on 'easy' or 'hard' mode: ")
    attempts = 0
    if mode == 'easy':
        attempts = 10
    if mode == 'hard':
        attempts = 5
    game_in_session = True
    while game_in_session:
        print(f"You have {attempts} remaining attempts left to guess the number.")
        guess = int(input("Make a guess: "))
        # Compare if the player got the number or not
        if guess == random_number:
            print(f"You got it! The number was {random_number}")
            game_in_session = False
        elif guess < random_number:
            print("To low")
            print("Guess again")
            print("")
            attempts -= 1
        elif guess > random_number:
            print("To high")
            print("Guess again")
            print("")
            attempts -= 1
        # End the game if the player ran out of guesses
        if attempts == 0:
            print("You ran out of attempts, you lose.")
            game_in_session = False


guess_the_number_the_game()
