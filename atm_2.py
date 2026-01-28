import random

users = {}

# Function to create account number of the user.

def create_account_number():
    return str(random.randint(100, 999))

# Function to register the users details.

def register():
    print('============== Register User Details ==============')
    name = input('Enter the username : ')
    password = input('Enter the password : ')
    acc_no = create_account_number()

    users[acc_no] = {
        "name": name,
        "password": password,
        "balance": 0
    }

    print("Register successfully...")
    print("Your account number is :", acc_no)

def login():
    print('======== LOGIN USER ID AND PASSWORD ==========')
    acc_no = input('Enter the account number : ')
    password = input('Enter the password : ')

    if acc_no in users and users[acc_no]["password"] == password:
        print(f"======== WELCOME TO ATM SYSTEM ========= {users[acc_no]}")
        return acc_no
    else:
        print("Invalid account number or password.... try again")
        return None

def check_balance(acc_no):
    print("Your balance is :", users[acc_no]["balance"])

def deposit(acc_no):
    amount = int(input("Enter the amount to deposit : "))
    if amount > 0:
        users[acc_no]["balance"] += amount
        print("Deposit Successful!")
    else:
        print("Invalid amount")

def withdrawn(acc_no):
    amount = int(input("Enter the withdrawal amount : "))
    if amount <= 0:
        print("Invalid amount")
    elif amount > users[acc_no]["balance"]:
        print("Insufficient balance")
    else:
        users[acc_no]["balance"] -= amount
        print("Withdrawal successful")

def atm_menu(acc_no):
    while True:
        print("\n------ ATM MENU -------")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice (1-4) : ")

        if choice == "1":
            check_balance(acc_no)
        elif choice == "2":
            deposit(acc_no)
        elif choice == "3":
            withdrawn(acc_no)
        elif choice == "4":
            print("Thank you for using ATM...")
            break
        else:
            print("Invalid choice")

def main_menu():
    while True:
        print("\n=========== ATM SYSTEM ===========")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter the option : ")

        if choice == "1":
            register()
        elif choice == "2":
            acc_no = login()
            if acc_no:
                atm_menu(acc_no)
        elif choice == "3":
            print("THANK YOU FOR VISIT")
            break
        else:
            print("Invalid option")

main_menu()
