pin=int(input("Enter the pin"))
acc_bal=0
if pin==2456:
    print("Welcome to the bank")
    while True:
        print("1.Deposit")
        print("2.Withdrawal")
        print("3.Balance Inquiry")
        print("4.Exit")

        choice=int(input("Enter your choice:"))
        print("/n")
        if(choice==1):
            amount=int(input("Enter the amount to deposit: "))
            acc_bal=acc_bal+amount
            print(f"Dear customer your account xxxxxxxx124 has been credited with {amount}")
        elif(choice==2):
            amount=int(input("Enter the amount to withdraw: "))
            if(amount<acc_bal):
                print(f"Dear customer your account xxxxxxxx124 has been debited with {amount}")
                acc_bal=acc_bal-amount
            else:
                print("Insufficient balance....!")
        elif(choice==3):
            print(f"Dear customer your account xxxxxxxx124 has {acc_bal}")
        else:
            print("Thank you....!")
            break
else:
    print("You have entered the Wrong Pin.")