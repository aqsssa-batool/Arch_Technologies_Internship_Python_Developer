
# ATM Simulation

class ATM:
    def __init__(self, balance=1000):
        self.balance = balance

    def check_balance(self):
        print("Your current balance is:", self.balance)

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Amount deposited successfully!")
        else:
            print("Invalid deposit amount!")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print("Please collect your cash.")
        else:
            print("Insufficient balance or invalid amount!")


class ATMController:
    def __init__(self):
        self.atm = ATM()

    def run(self):
        while True:
            print("\n===== ATM MENU =====")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.atm.check_balance()

            elif choice == "2":
                amount = float(input("Enter deposit amount: "))
                self.atm.deposit(amount)

            elif choice == "3":
                amount = float(input("Enter withdrawal amount: "))
                self.atm.withdraw(amount)

            elif choice == "4":
                print("Thank you for using ATM!")
                break

            else:
                print("Invalid choice! Please try again.")


# Run ATM System
controller = ATMController()
controller.run()
