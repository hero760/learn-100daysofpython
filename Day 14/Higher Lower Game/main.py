# import the function - random
import random
# import the python file - art.py
import art
# import the python file - game_data.py
import game_data

GAME_DATA_SIZE = len(game_data.data) - 1
# print(game_data.data[1]["name"])


# A game of comparing two values against each other and deciding which one has a bigger follower count
# The game will run until user picks the incorrect option
def higher_lower():
    score = 0
    # Creating a value (next_round_choice_a) that will get set during the while loop and utilized each loop
    next_round_choice_a = ''
    continue_playing = True
    while continue_playing:
        # Sets the first choice in the game to be compared against
        choice_a = game_data.data[random.randint(0, GAME_DATA_SIZE)]
        # override value from last round if there is one
        if next_round_choice_a == '':
            pass
        else:
            choice_a = next_round_choice_a
        print(art.logo)
        if score > 0:
            print(f"You're right! Your current score is: {score}")
        print(f"Compare A: {choice_a['name']}, a {choice_a['description']}, from {choice_a['country']}")
        print(art.vs)
        # Sets the second choice in the game to be compared against
        choice_b = game_data.data[random.randint(0, GAME_DATA_SIZE)]
        # Sets the correct answer for this loop and preps for next loop
        correct_answer = ""
        if choice_a['follower_count'] > choice_b['follower_count']:
            correct_answer = "a"
            next_round_choice_a = choice_a
        else:
            correct_answer = "b"
            next_round_choice_a = choice_b
        print(f"Against B: {choice_b['name']}, a {choice_b['description']}, from {choice_b['country']}")
        print("")
        user_guess = str.lower(input("Which do you think has more followers? "))
        if user_guess == correct_answer:
            score += 1
            for blank in range(100):
                print("\n")
        else:
            continue_playing = False
            for blank in range(100):
                print("\n")
            print(art.logo)
            print(f"Sorry, that's wrong. Final score: {score}")


higher_lower()
