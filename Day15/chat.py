# --- DATA CONFIGURATION ---

# Nested dictionary: Stores the requirements and price for each drink.
# This makes it easy to add or change drinks without rewriting logic.
MENU = {
    "espresso": {"water": 50, "coffee": 18, "milk": 0, "cost": 1.5},
    "latte": {"water": 200, "coffee": 24, "milk": 150, "cost": 2.5},
    "cappuccino": {"water": 250, "coffee": 24, "milk": 100, "cost": 3.0}
}

# Global dictionary: Tracks current levels of ingredients and total profit.
resources = {"water": 300, "milk": 200, "coffee": 100, "money": 0}


# --- HELPER FUNCTIONS ---

def is_resource_sufficient(order_ingredients):
    """
    Compares the ingredients needed for a drink against the current resources.
    order_ingredients: a dictionary like {'water': 50, 'coffee': 18...}
    """
    for item in order_ingredients:
        # resources.get(item, 0) looks for the ingredient in the resources dict.
        # If the required amount is more than what we have, we stop and return False.
        if order_ingredients[item] > resources.get(item, 0):
            print(f"Sorry, there is not enough {item}.")
            return False
    # If the loop finishes without finding a shortage, we have enough!
    return True


def process_coins():
    """
    Handles user financial input. Converts coin counts into a dollar float.
    Includes error handling to prevent crashes on non-numeric input.
    """
    print("Please insert coins.")
    try:
        # Calculate total value by multiplying input count by coin denomination.
        total = int(input("Quarters: ")) * 0.25
        total += int(input("Dimes: ")) * 0.10
        total += int(input("Nickels: ")) * 0.05
        total += int(input("Pennies: ")) * 0.01
        return total
    except ValueError:
        # If the user types a word instead of a number, catch the error.
        print("Invalid input. Please enter numbers.")
        return 0


# --- MAIN PROGRAM LOOP ---

# A flag variable to keep the machine running until 'off' is typed.
is_on = True

while is_on:
    # Prompt the user and convert to lowercase for consistent checking.
    choice = input("What would you like? (espresso/latte/cappuccino): ").lower()

    # Secret command for maintenance to shut down the machine.
    if choice == "off":
        is_on = False

    # Secret command for maintenance to see current resource levels.
    elif choice == "report":
        print(
            f"Water: {resources['water']}ml\nMilk: {resources['milk']}ml\nCoffee: {resources['coffee']}g\nMoney: ${resources['money']}")

    # Check if the user's input matches a key in our MENU dictionary.
    elif choice in MENU:
        drink = MENU[choice]  # Retrieve the specific dictionary for that drink.

        # Step 1: Check if we have enough water/milk/coffee.
        if is_resource_sufficient(drink):

            # Step 2: If resources are good, ask for money.
            payment = process_coins()

            # Step 3: Check if the user inserted enough money.
            if payment >= drink["cost"]:
                # Calculate change and round to 2 decimal places (cents).
                change = round(payment - drink["cost"], 2)
                print(f"Here is ${change} in change.")

                # Update profit in the resources dictionary.
                resources["money"] += drink["cost"]

                # Step 4: Deduct ingredients from resources.
                for item in drink:
                    # We only deduct water, milk, and coffee (skip the 'cost' key).
                    if item != "cost":
                        resources[item] -= drink[item]

                print(f"Here is your {choice} ☕. Enjoy!")
            else:
                # Refund logic if payment is too low.
                print("Sorry, that's not enough money. Money refunded.")