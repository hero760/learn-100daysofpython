MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}


def coffee_choice(user_coffee_choice):
    user_input = user_coffee_choice
    out_of_resources = False
    print(f'{user_input} will cost ${MENU[f"{user_input}"]["cost"]}')
    # Set new water value
    # if "water" in MENU[user_input]["ingredients"]:
    #     print("water")
    #     new_water_value = resources["water"] - MENU[user_input]["ingredients"]["water"]
    #     resources["water"] = new_water_value
    # Set new coffee value
    # if "coffee" in MENU[user_input]["ingredients"]:
    #     print("coffee")
    #     new_coffee_value = resources["coffee"] - MENU[user_input]["ingredients"]["coffee"]
    #     resources["coffee"] = new_coffee_value
    # Set new milk value
    for user_input in MENU[user_input]["ingredients"]:
        print("test")
    # if "milk" in MENU[user_input]["ingredients"]:
    #     print("milk")
    #     new_milk_value = resources["milk"] - MENU[user_input]["ingredients"]["milk"]
    #     resources["milk"] = new_milk_value
    # Check the resource values, if values are valid then it will process money and make the drink
    # if resources["water"] < MENU[user_input]["ingredients"]["water"]:
    #     print("Sorry there is not enough water.")
    # if resources["coffee"] < MENU[user_input]["ingredients"]["coffee"]:
    #     print("Sorry there is not enough coffee.")
    # if user_input == MENU[user_input]["ingredients"]["milk"]:
    #     if resources["milk"] < MENU[user_input]["ingredients"]["milk"]:
    #         print("Sorry there is not enough milk.")
    if not out_of_resources:
        # Process the money
        quarters = .25 * int(input("How many quarters?: "))
        dimes = .10 * int(input("How many dimes?: "))
        nickles = .05 * int(input("How many nickles?: "))
        pennies = .01 * int(input("How many pennies?: "))
        total_cash = quarters + dimes + nickles + pennies
        if total_cash < MENU[user_input]["cost"]:
            print("Sorry that's not enough money. Refunding money.")
        else:
            refund = round(total_cash - MENU[user_input]["cost"], 2)
            print(f"Here is ${refund} in change.")
            print(f"Here is your {user_input} ☕. Enjoy!")


def coffee_machine():
    run_machine = True
    while run_machine:
        user_input = str.lower(input("What would you like? (espresso/latte/cappuccino): "))
        if user_input == "off":
            run_machine = False
        elif user_input == "report":
            print(resources)
        elif user_input == "espresso":
            coffee_choice("espresso")
        elif user_input == "latte":
            coffee_choice("latte")
        elif user_input == "cappuccino":
            coffee_choice("cappuccino")


coffee_machine()
