from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
coffee_machine = CoffeeMaker()
money_machine = MoneyMachine()
menu = Menu()
latte = MenuItem(water=200, coffee=24, milk=150, cost=2.5, name="latte")
espresso = MenuItem(water=50, coffee=18, milk=0, cost=1.5, name="espresso")
cappuccino = MenuItem(water=250, coffee=24, milk=100, cost=3, name="cappuccino")
run_machine = True
while run_machine:
    money_machine.report()
    coffee_machine.report()
    user_choice = input(f"What would you like? {menu.get_items()} ")
    is_resource_sufficient = coffee_machine.is_resource_sufficient(menu.find_drink(user_choice))
    order = menu.find_drink(user_choice)
    if is_resource_sufficient:
        money_machine.make_payment(order.cost)
        coffee_machine.make_coffee(order)
