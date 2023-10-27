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
        # elif user_input == "espresso":
            # TODO Use MENU to subtract from resources
            # TODO check if there is enough resources
            # TODO process coins (pennies, nickles, dimes, and quarters) --- Cost $1.50 --- Give change back
        # elif user_input == "latte":
            # TODO Use MENU to subtract from resources
            # TODO check if there is enough resources
            # TODO process coins (pennies, nickles, dimes, and quarters) --- Cost $2.50 --- Give change back
        # elif user_input == "cappuccino":
            # TODO Use MENU to subtract from resources
            # TODO check if there is enough resources
            # TODO process coins (pennies, nickles, dimes, and quarters) --- Cost $3 --- Give change back

        run_machine = False
        print("test")


coffee_machine()
