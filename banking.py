accounts=[]
def create_account():
    account_number=input("Enter Account Number: ")
    account_name=input("Enter Account Holder Name: ")
    balance=float(input("Enter Initial Balance: "))
    account=[account_number,account_name,balance]
    accounts.append(account)
    print("Account created successfully!")
def deposit():
    account_number=input("Enter Account Number: ")
    amount=float(input("Enter Deposit Amount: "))
    for account in accounts:
        if account[0]==account_number:
            account[2]+=amount
            print("Amount deposited successfully!")
            return
    print("Account not found!")
def withdraw():
    account_number=input("Enter Account Number: ")
    amount=float(input("Enter Withdrawal Amount: "))
    for account in accounts:
        if account[0]==account_number:
            if account[2]>=amount:
                account[2]-=amount
                print("Withdrawal successful!")
            else:
                print("Insufficient Balance!")
            return
    print("Account not found!")

def check_balance():
    account_number=input("Enter Account Number: ")
    for account in accounts:
        if account[0]==account_number:
            print("\nAccount Number :",account[0])
            print("Account Holder :",account[1])
            print("Balance        :",account[2])
            return
    print("Account not found!")
def view_accounts():
    if len(accounts)==0:
        print("No accounts found.")
    else:
        print("\nAll Accounts")
        print("-"*40)
        for account in accounts:
            print("Account Number :",account[0])
            print("Account Holder :",account[1])
            print("Balance        :",account[2])
            print("-"*40)