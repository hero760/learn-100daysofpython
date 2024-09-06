import art

print(art.logo)
bids = {}
finish_bidding = False
winning_bid = 0
winning_name = ""
while not finish_bidding:
    name = input("What is your name?: ")
    offer_price = int(input("What is your bid?: $"))
    bids[name] = offer_price
    # Figure out if there are other bidders and if the program is going to end
    other_bidders = input("Are there any other bidders? Type 'yes' or 'no': ")
    if other_bidders == 'no':
        finish_bidding = True
        # Look for the highest bidder
        for bidder in bids:
            bid = bids[bidder]
            if winning_bid < bid:
                winning_bid = bid
                winning_name = bidder
        # Clear the screen
        for blank in range(100):
            print("\n")
        # Print out the winner of the bid
        print(f"The winner is {winning_name} with a bid of ${winning_bid}")
    else:
        # Clear the screen
        for blank in range(100):
            print("\n")
