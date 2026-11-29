from datetime import date
def user_name():
    return input("Enter a username for you. ").strip()
name = user_name()
print(f"Welcome, {name}")
money = int(input("Enter your balance amount. "))
def money_transaction():
    return str(input("What did you do with your money?. ")).lower()
def used_amount():    
    return int(input("How much?. "))
transaction = money_transaction()
spend = used_amount()
if transaction == "add":
    new_amount = spend + money 
    print(f"Your new balance is {new_amount}. ")
    today = date.today()
    print(f"Today's date is {today}")
elif transaction == "subtract":
    new_amount = money - spend
    print(f"Your new balance is {new_amount}. ")
    print("Wow don't go on spending too much money. ") 
    today = date.today()
    print(f"Today's date is {today}")
else:
    print("Invalid input. ")
