
def money_input():
    money_quarters = int(input("Quarters: ")) * 0.25
    money_dimes = int(input("Dimes: ")) * 0.10
    money_nickels = int(input("Nickels: ")) * 0.05
    money_pennies = int(input("Pennies: ")) * 0.01
    return (money_quarters+money_dimes+money_nickels+money_pennies)



Resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "money": 0,
}
while True:
    customer = input("what would you like? ").lower()
# dealing with the espresso
    if customer =="espresso":
        if Resources["water"]>=50 and Resources["coffee"]>=18:
            paid = money_input()
            if paid >=1.50:
                Resources["water"]-=50
                Resources["coffee"]-=18
                Resources["money"]+=1.5
                balance = paid - 1.50
                print(f"Your balance is {balance:.2f}")
                print("Enjoy your Espresso")
            else:
                (print("INSUFFICIENT FUNDS"))

        else:
            if Resources["water"]<50:
                print("not enough water")
            elif Resources["coffee"]< 18:
                print("not enough coffee")
            break
    #dealing with the latte
    elif customer == "latte":
        if Resources["water"] >= 200 and Resources["coffee"] >= 24 and Resources["milk"] >=150:
            paid = money_input()
            if paid>=2.50:
                Resources["water"]-=200
                Resources["milk"]-=150
                Resources["coffee"]-=24
                Resources["money"] += 2.5
                balance = paid - 2.50
                print(f"Your balance is {balance:.2f}")
                print("Enjoy your latte")
            else:
                print("INSUFFICIENT FUNDS")
        else:
            if Resources["water"]<200:
                print("not enough water")
            elif Resources["coffee"]< 24:
                print("not enough coffee")
            elif Resources["milk"]<150:
                print("not enough milk")
            break
    #dealing with the cappuccino
    elif customer == "cappuccino":
        if Resources["water"] >= 250 and Resources["coffee"] >= 24 and Resources["milk"] >= 100:
            paid = money_input()
            if paid>=3.00:
                Resources["water"]-=250
                Resources["milk"]-=100
                Resources["coffee"]-=24
                Resources["money"] += 3.00
                balance = paid - 3.00
                print(f"Your balance is {balance:.2f}")
                print("Enjoy your Cappuccino")
            else:
                print("INSUFFICIENT FUNDS")
        else:
            if Resources["water"]<250:
                print("not enough water")
            elif Resources["coffee"]< 24:
                print("not enough coffee")
            elif Resources["milk"]<100:
                print("not enough milk")
            break
    elif customer == "resources":
        for key, value in Resources.items():
            print(key, value)
        break
    elif customer == "off":
        print("system shut down, see you tomorrow")
        break
    else:
        print("Please enter the right drink")



