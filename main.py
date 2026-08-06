from banking import create_account,deposit,withdraw,check_balance,view_accounts
while True:
    print("\n" + "="*50)
    print("Banking Management System")
    print("="*50)
    print("1.Create Account")
    print("2.Deposit Money")
    print("3.Withdraw Money")
    print("4.Check Balance")
    print("5.View All Accounts")
    print("6.Exit")
    choice=input("Enter your choice: ")
    if choice=="1":
        create_account()
    elif choice=="2":
        deposit()
    elif choice=="3":
        withdraw()
    elif choice=="4":
        check_balance()
    elif choice=="5":
        view_accounts()
    elif choice=="6":
        print("Thank you for using Banking Management System.")
        break
    else:
        print("Invalid Choice!")