class Account:
    def __init__(self, account_number, account_holder, account_balance=0.0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.account_balance = account_balance

    # deposit method
    def deposit(self, amount):
        if amount > 0:
            self.account_balance += amount
            print(f"✅ {self.account_holder} deposited ₦{amount}. New balance: ₦{self.account_balance}")
        else:
            print("❌ Deposit amount must be greater than zero.")

    # withdraw method
    def withdraw(self, amount):
        if amount <= 0:
            print("❌ Withdrawal amount must be greater than zero.")
        elif amount > self.account_balance:
            print("❌ Insufficient funds! Transaction cancelled.")
        else:
            self.account_balance -= amount
            print(f"💸 {self.account_holder} withdrew ₦{amount}. Remaining balance: ₦{self.account_balance}")

    # check balance method
    def check_balance(self):
        print(f"💰 {self.account_holder}'s current balance: ₦{self.account_balance}")
        return self.account_balance


# --- Testing the program ---

# create an account
my_account = Account("1234567890", "Kourtcy", 5000.0)

# perform transactions
my_account.deposit(2000)
my_account.withdraw(1500)
my_account.check_balance()

print("-----------")

# create another account
friend_account = Account("9876543210", "Sultana", 10000.0)
friend_account.deposit(500)
friend_account.withdraw(3000)
friend_account.check_balance()
