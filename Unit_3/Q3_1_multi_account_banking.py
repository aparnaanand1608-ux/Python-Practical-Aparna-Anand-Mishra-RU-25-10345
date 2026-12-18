# Name: Aparna Anand Mishra
# Roll No: RU-25-10345 

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_no, owner, balance=0):
        if not self.validate_account(account_no):
            raise ValueError("Account number must contain at least 5 digits.")
        self._account_no = account_no
        self.owner = owner
        self.__balance = float(balance)
        self.history = ["Account opened"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account(number):
        return str(number).isdigit() and len(str(number)) >= 5

    @classmethod
    def update_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
            return
        self.__balance += amount
        self.history.append(f"Deposited {amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0 or amount > self.__balance:
            print("Invalid amount or insufficient balance.")
            return
        self.__balance -= amount
        self.history.append(f"Withdrew {amount:.2f}")

    def transfer(self, other, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append(f"Transferred {amount:.2f} to {other._account_no}")
            other.history.append(f"Received {amount:.2f} from {self._account_no}")
        else:
            print("Transfer failed: check amount and balance.")

    def show(self):
        print(self._account_no, self.owner, "Balance:", round(self.__balance, 2))
        print("History:", self.history)

accounts = {}
while True:
    print("\\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Show 6.Interest rate 7.Exit")
    choice = input("Choose: ")
    try:
        if choice == "1":
            number = input("Account number (5+ digits): ")
            owner = input("Owner: ")
            accounts[number] = BankAccount(number, owner, float(input("Opening balance: ")))
        elif choice in ("2", "3", "5"):
            number = input("Account number: ")
            account = accounts[number]
            if choice == "2": account.deposit(float(input("Amount: ")))
            elif choice == "3": account.withdraw(float(input("Amount: ")))
            else: account.show()
        elif choice == "4":
            source = accounts[input("From account: ")]
            target = accounts[input("To account: ")]
            source.transfer(target, float(input("Amount: ")))
        elif choice == "6":
            BankAccount.update_interest_rate(float(input("New rate (e.g. 0.05): ")))
            print("Updated rate:", BankAccount.interest_rate)
        elif choice == "7":
            break
        else:
            print("Invalid choice")
    except (ValueError, KeyError) as error:
        print("Error:", error)
print("Total accounts:", BankAccount.total_accounts)
