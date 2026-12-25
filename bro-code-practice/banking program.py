## Banking Program

def check_balance(balance):
    print(f"Your Balance is ${balance:.2f}")

def withdraw(balance):
    amount=float(input("Please enter the amount you want to withdraw: "))
    if amount <0:
        print("That's not a valid amount. Please enter a valid amount! ")
    elif amount ==0:
        print("Please enter an amount greater than zero! ")
    elif amount <= balance :
        print(f"You have withdrawn ${amount:.2f} from your account. ")
        balance = balance - amount
        print(f"Your remaining balance is ${balance:.2f} ")
    else:
        print("You don't have sufficient balance in your account to make this withdrawl. ")\

    return balance

def deposit(balance):
    amount=float(input("Please enter the amount you want to deposit: "))
    if amount < 0:
        print("That's not a valid amount. Please enter a valid amount! ")
    elif amount ==0:
        print("Please enter an amount greater than zero! ")
    else:
        print(f"You have succesfully deposited  ${amount:.2f} in  your account. ")
        balance +=  amount
        print(f"Your current balance is ${balance:.2f} ")

    return balance

def main():
    balance = 0.00
    is_running = True

    while is_running:
        print("********************************")
        print("Welcome to Online Banking System")
        print("1. Show Balance")
        print("2. Withdraw")
        print("3. Deposit")
        print("4. Exit")
        print("********************************")
        choice = int(input("Please enter your choice (1-4): "))

        if choice==1:
            check_balance(balance)
        elif choice==2:
            updated_balance = withdraw(balance)
            balance = updated_balance
        elif choice==3:
            updated_balance = deposit(balance)
            balance = updated_balance
        elif choice==4:
            is_running=False
        else:
            print("**************************")
            print("Please enter a valid choice. ")
            print("**************************")

    print("********************************")
    print("Thanks you for banking with us. Have a great day!")
    print("********************************")

if __name__ == '__main__':
    main()