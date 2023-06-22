# --------------------- Our Blackjack House Rules ---------------------
# The deck is unlimited in size.
# There are no jokers.
# The Jack/Queen/King all count as 10.
# The Ace can count as 11 or 1.
# Use the following list as the deck of cards:
# cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
# The cards in the list have equal probability of being drawn.
# Cards are not removed from the deck as they are drawn.
# The computer is the dealer.

import art
import random


def calculate_score(hand):
    score = 0
    for card in hand:
        score += card
    return score


def draw_card(cards):
    card = random.choice(cards)
    return card


def dealer_draw(dealer_cards, dealer_score, cards):
    cards = cards
    dealer_hand = dealer_cards
    dealer_score = calculate_score(dealer_cards)
    if dealer_score < 17:
        dealer_cards += [draw_card(cards)]
        dealer_score = calculate_score(dealer_cards)
        return dealer_draw(dealer_hand, dealer_score, cards)
    else:
        print(dealer_hand)
        print(dealer_score)
        return dealer_hand, dealer_score


def player_draw(player_cards, player_score, cards):
    player_cards += [draw_card(cards)]
    player_score = calculate_score(player_cards)
    return player_cards, player_score


def blackjack():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    play_game = True
    # play_game = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower()
    while play_game:
        # Set the beginning player cards
        player_cards = []
        dealer_cards = []
        player_cards += [draw_card(cards)] + [draw_card(cards)]
        dealer_cards += [draw_card(cards)]
        player_score = calculate_score(player_cards)
        dealer_score = calculate_score(dealer_cards)
        print(art.logo)
        print(f"Your cards: {player_cards}, current score: {player_score}")
        print(f"Computer's first card: {dealer_cards}")
        continue_player_dealing = True
        while continue_player_dealing:
            player_deal_choice = input("Type 'y' to get another card, type 'n' to pass: ").lower()
            if player_deal_choice == "y":
                player_cards, player_score = player_draw(player_cards, player_score, cards)
                if player_score > 21:
                    # TODO computer needs to draw
                    # dealer_cards, dealer_score = dealer_draw(dealer_cards, dealer_score, cards)
                    print(f"Your final hand: {player_cards}, final score: {player_score}")
                    print(f"Computer's final hand: {dealer_cards}, final score: {dealer_score}")
                    continue_player_dealing = False
                # print(f"Your cards: {player_cards}, current score: {player_score}")
                # print(f"Computer's first card: {dealer_cards}")
        # TODO When finished with coding
        #  make an if statement on continuing game or not
        play_game = False


blackjack()
