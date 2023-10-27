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


def coffee_machine():
    run_machine = True
    while run_machine:
        user_input = str.lower(input("What would you like? (espresso/latte/cappuccino): "))
        if user_input == "off":
            run_machine = False
        elif user_input == "report":
            print(resources)
        elif user_input == "espresso":
            # print(f'Espresso will cost ${MENU["espresso"]["cost"]}')
            # Set new water value
            new_water_value = resources["water"] - MENU["espresso"]["ingredients"]["water"]
            resources["water"] = new_water_value
            # Set new coffee value
            new_coffee_value = resources["coffee"] - MENU["espresso"]["ingredients"]["coffee"]
            resources["coffee"] = new_coffee_value
            # Check the resource values, if values are valid then it will process money and make the drink
            if resources["water"] < 0:
                print("Sorry there is not enough water.")
            elif resources["coffee"] < 0:
                print("Sorry there is not enough coffee.")
            else:
                # Process the money
                quarters = .25 * int(input("How many quarters?: "))
                dimes = .10 * int(input("How many dimes?: "))
                nickles = .05 * int(input("How many nickles?: "))
                pennies = .01 * int(input("How many pennies?: "))
                total_cash = quarters + dimes + nickles + pennies
                if total_cash < MENU["espresso"]["cost"]:
                    print("Sorry that's not enough money. Refunding money.")
                else:
                    refund = total_cash - MENU["espresso"]["cost"]
                    print(f"Here is ${refund} in change.")
                    print("Here is your espresso ☕. Enjoy!")


        # elif user_input == "latte":
            # TODO Use MENU to subtract from resources
            # TODO check if there is enough resources
            # TODO process coins (pennies, nickles, dimes, and quarters) --- Cost $2.50 --- Give change back
            # TODO make coffee
            # # Set new water value
            # new_water_value = resources["water"] - MENU["espresso"]["ingredients"]["water"]
            # resources["water"] = new_water_value
            # # # Set new milk value
            # # new_milk_value = resources["milk"] - MENU["espresso"]["ingredients"]["milk"]
            # # resources["milk"] = new_milk_value
            # # Set new coffee value
            # new_coffee_value = resources["coffee"] - MENU["espresso"]["ingredients"]["coffee"]
            # resources["coffee"] = new_coffee_value
        # elif user_input == "cappuccino":
            # TODO Use MENU to subtract from resources
            # TODO check if there is enough resources
            # TODO process coins (pennies, nickles, dimes, and quarters) --- Cost $3 --- Give change back
            # TODO make coffee

        run_machine = False
        print("test")


coffee_machine()
