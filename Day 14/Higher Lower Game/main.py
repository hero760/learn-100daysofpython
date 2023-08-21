import random
import art
import game_data
# TODO request input from user on if A or B is higher
# TODO count score as user picks correct higher lower guess
# TODO end game on incorrect higher lower guess

GAME_DATA_SIZE = len(game_data.data) - 1


# print(game_data.data[1]["name"])
def higher_lower():
    # A game of comparing two values against each other and deciding which one has a bigger follower count
    # The game will run until user picks the incorrect option
    score = 0
    next_round_value = ''
    continue_playing = True
    while continue_playing:
        # Sets the first choice in the game to be compared against
        value_a = game_data.data[random.randint(0, GAME_DATA_SIZE)]
        # override value from last round if there is one
        if next_round_value == '':
            pass
        else:
            value_a = next_round_value
        print(art.logo)
        print(f"Compare A: {value_a['name']}, a {value_a['description']}, from {value_a['country']}")
        print(art.vs)
        # Sets the second choice in the game to be compared against
        value_b = game_data.data[random.randint(0, GAME_DATA_SIZE)]
        next_round_value = value_b
        print(f"Against B: {value_b['name']}, a {value_b['description']}, from {value_b['country']}")
        print("")
        user_guess = str.lower(input("Which do you think has more followers?"))


higher_lower()
