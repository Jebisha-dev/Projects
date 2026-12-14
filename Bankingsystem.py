customer_name=input("Enter your name:")
Account_number=input("Enter your account number:")
Phone_number=input("Enter the phone number:")
Account_type=input("Enter the account type savings or Current:")
Initial_balance=int(input("The initial balance is:"))

class BankAccountant:
    def  __init__(self,Customer_name,Account_number,Phone_number,Account_type,Initial_balance):
        self.Customer_name=Customer_name
        self.Account_number=Account_number
        self.Phone_number=Phone_number
        self.Account_type=Account_type
        self.Initial_balance=Initial_balance

    def displaydetails(self):
        print("Customer_name:",self.Customer_name)
        print("Account_number:",self.Account_number)
        print("Phone_number:",self.Phone_number)
        print("Account-type:",self.Account_type)
        print("Initial_balance:",self.Initial_balance)

obj=BankAccountant(customer_name,Account_number,Phone_number,Account_type,Initial_balance)
obj.displaydetails()

        
