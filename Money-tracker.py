
from datetime import date

def user_name():
    return input("Enter a username for you: ").strip()

name = user_name()
print(f"Welcome, {name}!")

money = int(input("Enter your balance amount: "))


def money_transaction():
    return input("What do you want to do with your money? (add/subtract): ").lower()


def used_amount():
    return int(input("How much? "))


repeat = "Y"

while repeat == "Y":

    transaction = money_transaction()
    spend = used_amount()

    if transaction == "add":
        money = money + spend
        print(f"Your new balance is {money}.")

    elif transaction == "subtract":
        if spend > money:
            print("Insufficient balance!")
        else:
            money = money - spend
            print(f"Your new balance is {money}.")
            print("Wow, don't go on spending too much money!")

    else:
        print("Invalid input.")

    today = date.today()
    print(f"Today's date is {today}")

    repeat = input("Do you want to continue? [Y/N]: ").upper()

print("Thank you for using the tracker!")
print(f"Your final balance is {money}.")
