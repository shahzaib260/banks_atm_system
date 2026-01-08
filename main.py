import pickle
import random
import os


if os.path.exists("bank_data.pkl") and os.path.getsize("bank_data.pkl") > 0:
    try:
        with open("bank_data.pkl", "rb") as f:
            data = pickle.load(f)
    except Exception as e:
        print("Error loading data:", e)
        data = {}

class bankAccount:
    def __init__(self, name,accNo, balance = 0):
        self.name = name
        self.balance = balance
        self.accNo = accNo

    def deposit(self, amount):
        print(f"Hey {self.name}, You deposited {amount} in your account, {self.accNo}")
        self.balance += amount
        print(f"Hey {self.name}, Your updated balance is {self.balance}")

    def withdraw(self, amount):
        if amount <= self.balance:
            print(f"Hey {self.name}, You withdraw {amount} from your account, {self.accNo}")
            self.balance = self.balance - amount
            print(f"Hey {self.name}, Your updated balance is {self.balance}")
        
        else:
            print("Insufficient balance")

    def checkBalance(self):
        print(f"Hey {self.name}, Your Balance is {self.balance} in account, {self.accNo}")
    

data = {}

if os.path.exists("bank_data.pkl") and os.path.getsize("bank_data.pkl") > 0:
    with open("bank_data.pkl", "rb") as f:
        data = pickle.load(f)
   


def save_data():
    with open("bank_data.pkl", "wb") as f:
        pickle.dump(data, f)

while True:

    print(f"1. Have You Existing Account\n2. Open a New Account")
    account = int(input("Enter Your Choice Number "))
    if account == 1:
        name = input("Enter your name ").capitalize()
        if name in data:
            account1 = data[name]["account"]
            
            while True:
                print("1. Cash Depsit\n2. Cash Withdrawal\n3. Check Balance\n4. Exit")
                choice = int(input("Enter Your Choice "))
                if choice == 1:
                    amt = int(input("Enter Amount You Want to Deposit "))
                    account1.deposit(amt)
                    save_data()
                elif choice == 2:
                    pin = int(input("Enter PIN "))
                    if pin == data[name]["pin"]:
                        amt = int(input("Enter Amount You Want to Withdraw "))
                        account1.withdraw(amt)
                        save_data()
                    elif pin != data[name]["pin"]:
                        print("Please enter correct pin ")
                elif choice == 3:
                    account1.checkBalance()
                elif choice == 4:
                    print("Thanks For Using our Bank")
                    break
                else:
                    print("Try valid number")
        else:
            print("account not found!")
    elif account == 2:
        name = input("Enter you name: ")
        pin = int(input("Create your ATM PIN "))
        accNo = random.randint(100000, 999999)
        data[name] = {
            "account" : bankAccount(name,accNo),
            "pin" : pin,
            "accountno": accNo
        }
        save_data()
        continue
    else:
        print("Try valid Number")