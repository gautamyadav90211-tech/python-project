# class Bank:
#     def __init__(self):
#         print(id(self))
#         self.account = ""
#         self.balance = 0

#     def menu(self):
#         user_input = input("""
# What do you want to do?
# 1. Create account number
# 2. Check balance
# 3. Deposit money
# 4. Withdraw money
# """)

#         if user_input == "1":
#             self.create_account()
#         elif user_input == '2':
#             self.check_balance()
#         elif user_input == '3':
#             self.deposite_money()
#         elif user_input == '4':
#             self.withdrawal_money()
#         else:
#             exit()
#         def create_account(self):
#             user_account = input("enteryour account number: ")
#             self.account = user_account
#             user_balance = int(input("enter your balance: "))
#             self.balance = user_balance
#             self.menu()
#         def check_balance(self):
#             user_account = input("enter your account: ")
           
#             if  user_account == self.account:
#                 print("show balance", self.balance)
#             else:
#                 print("chal chor sala: ")

#         def deposite_money(self):
#             user_account = input("enter your account")
#             user_account = self.account
#             if user_account == self.account:
#                 self.balance = self.balance + deposite_money
#                 print("depositemoney: ", self.balance)
#             else:
#                 print("chal sala chor")

#         def withdrawal(self):
#             user_account = input("enter your account")
#             user_account = self.account
#             amount = int(input("enter your ithdrawal money"))
#             if amount <= self.balance:
#                 self.balance = self.balance - amount
#                 print("withdrawal successfully: ", self.balance)
#             else:
#                 print("chal garib")
#             self.menu()
        
# chatgpt code
class Bank:
    def __init__(self):
        self.account = ""
        self.balance = 0

    def menu(self):
        while True:
            user_input = input("""
What do you want to do?
1. Create account
2. Check balance
3. Deposit money
4. Withdraw money
5. Exit
""")

            if user_input == "1":
                self.create_account()
            elif user_input == "2":
                self.check_balance()
            elif user_input == "3":
                self.deposite_money()
            elif user_input == "4":
                self.withdrawal()
            elif user_input == "5":
                break
            else:
                print("Invalid choice")

    def create_account(self):
        if self.account:
            print("Account already exists")
            return

        self.account = input("Enter account number: ")
        self.balance = 0

    def check_balance(self):
        user_account = input("Enter account number: ")
        if self.account and user_account == self.account:
            print("Balance:", self.balance)
        else:
            print("Account not found")

    def deposite_money(self):
        user_account = input("Enter account number: ")
        if self.account and user_account == self.account:
            amount = int(input("Enter deposit amount: "))
            if amount > 0:
                self.balance += amount
                print("Balance:", self.balance)
            else:
                print("Enter a positive amount")
        else:
            print("Account not found")

    def withdrawal(self):
        user_account = input("Enter account number: ")
        if self.account and user_account == self.account:
            amount = int(input("Enter withdrawal amount: "))
            if 0 < amount <= self.balance:
                self.balance -= amount
                print("Withdrawal successful. Balance:", self.balance)
            else:
                print("Invalid amount or insufficient balance")
        else:
            print("Account not found")


b1 = Bank()
b1.menu()
            


        
    
    

    