#ATM Transaction System

pin = 1234
print("Welcome to the ATM Transaction Simulator")
user_pin=int(input("Enter your PIN: "))
balance=1000
if(pin==user_pin):
    print("You PIN is correct . Now you can acess your account")

    while True:
        print("----ATM Menu----")
        print("1.Check Balance")
        print("2.Deposit Money")
        print("3.Withdraw Money")
        print("4.Exit")

        choice=int(input("Enter your choice :"))
        
        if choice==1:
            print("Your balance is : ",balance)
            continue
        elif choice==2:
            amount=float(input("Enter the ampunt to deposit : "))
            if amount<=0:
                print("Invalid amount!.Please enter a positive value.")
                continue
            else:
                balance+=amount
                print("Amount deposited successfully.")
        elif choice==3:
            amount=float(input("Enter the amount to withdraw : "))
            if amount<=0:
                print("Invalid amount!.Please enter a positive value.")
                continue
            elif amount>balance:
                print("Insufficient balance!.")
                continue
            else:
                balance-=amount
                print("Amount withdrawn successfully.")

        elif choice==4:
            print("Thank you for using the ATM Transaction Simulator. Goodbye!")
            break
        else:
            print("Invalid choice!. Please select a valid option.")
else:
    print("Invalid PIN!. Please try again.")