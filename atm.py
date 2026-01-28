import random
users = {}
def create_account_number():
    accoount_no = str(random.randint(10,99))
    return
    
def register():
    print('============== Register User Details ==============')
    name = input('Enter the username :')
    Password = input('Enter the password : ')
    accoount_no = create_account_number()
    
    users[accoount_no] = {  #---------------------------- > dictionary
        "name": name,
        "password": Password,
        "balance" : 0
}
    print("Register successfully...")
    print("your account number is :", accoount_no)
    
def login():
    print('========lOGIN USER ID AND PASSOWRD ===========')
    
    acc_no = input('Enter the account number :')
    password = input('Enter the password : ')
    
    if acc_no in users and users[acc_no]["password"] == password:
        print(f"========WELCOME TO ATM SYSTEM========== {users[acc_no]["name"]}")
        return acc_no
    else:
        print("Invalid account number or password.... try again")
        return None

def check_balance(acc_no):
  balance = users[acc_no]["balance"]
  print("your balance is : ", balance)
    
def deposit(acc_no):
    print("============= Deposit Money ==========")
    amount = int(input("Enter the amount : "))
    if amount >0:
        users ["balance"]+= amount
    print("Deposit Successful !")
    print("Your balance is :", users ["balance"])  
    

def withdrawn(acc_no):
        amount = float(input("Enter the amount of withdrawn :  "))
        if amount <=0:
            print("invalid amount is entered...")
        elif amount > users[acc_no]["balance"]:
            print("insufficient balance")
        else :
            users[acc_no]["balance"] -= amount
            print("withdrawal Successfully...")

def atm_menu(acc_no):
    while True:
        print("------ ATM MENU -------")
        print("1. Cheak Balance")
        print("2. Deposit Money")
        print("3. Withdrawn Money")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4) : ")
        if choice == "1":
             check_balance()            
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdrawn()
        elif choice == "4":
            print("Thank you for using ATM...")
            break
        else:
            print('Invalid choice ! please try again later.')
        
def main_menu():
    while True:
        print("=========== ATM SYSTEM ===========")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        
        choice = input(" Enter the option : ")
        if choice == "1":
            register()
        elif choice == "2":
            acc_no = login()
            if acc_no :
                atm_menu(acc_no)
            elif choice == "3":
                print("THANK YOU")
                break
            else :
             print('Invalid option')  
  

              