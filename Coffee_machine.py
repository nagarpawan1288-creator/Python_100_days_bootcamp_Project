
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





profit = 0


def coins():
    """Returns the total calculated from coins inserted"""
    print("Please insert coins")
    quarters = int(input("How many quarters ?\n")) * 0.25
    dimes = int(input("How many dimes ?\n"))* 0.10
    nickles = int(input("How many nickles ?\n")) * 0.05
    pennies = int(input("How many pennies ?\n")) * 0.01
    cash =  quarters + dimes + nickles + pennies
    return cash

def check_resources(order_drink,drink_name):
    """Returns True when order can be made, False if ingredients are not available"""
    for item in order_drink:
        if order_drink[item] >= resources[item]:
            print(f"Sorry there is not enough  {item} !. for making {drink_name} needs {order_drink[item]}ml {item}.")
            print("enter 'report' for checking resources.")
            return False
    return True


def check_transaction(money,drink_cost):
    """Returns True when money is sufficient, False if money is not insufficient"""
    if money >=drink_cost:
        change = round((money-drink_cost),2)
        print(f"Here is your change: {change}")
        global profit
        profit+= drink_cost
        return True
    else:
        print("Sorry that's not enough money.Money refunded")
        return False

def make_coffee(drink_name,order_ingredients):
    """Deduct the required ingredients from the resources"""
    for item in order_ingredients:
        resources[item] -= order_ingredients[item]
    print(f"Here is your {drink_name}🍵 coffee")




is_on = True
while is_on:
    user = input("What would you like? (espresso/latte/cappuccino): or enter 'off' to stop. \n")
    if user =="off":
        is_on = False
    elif user =="report":
        print(f"Water : {resources['water']} ml left.")
        print(f"Milk : {resources['milk']} ml left.")
        print(f"Coffee : {resources['coffee']} gm left.")
        print(f"money : {profit} $")
    else:
        drink = MENU[user]
        if check_resources(order_drink=drink["ingredients"],drink_name=user):
            payment = coins()
            if check_transaction(money=payment,drink_cost=drink["cost"]):
                make_coffee(drink_name=user,order_ingredients=drink["ingredients"])















