def show_balance():
    print(f"Your current balance is: ${balance:.2f}")
def deposit():
    amount = float(input("Enter amount to deposit: "))

    if amount < 0:
        print("INVALID AMOUNT")
        return 0
    else:
        return amount
def withdraw():
    amount = float(input("Enter amount to withdraw: "))
    
    if amount > balance:
        print("INSUFFICIENT FUNDS")
        return 0
    elif amount < 0:
        print("INVALID AMOUNT")
        return 0
    else:
        return amount

balance = 0
is_running = True


while True:
    print("_______________________________")
    print("_____ Welcome to the ATM ______")
    print("1. Show Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
    print("4. Exit")

    choice = input("Choose an option (1 to 4): ")
    
    if choice == '1':
      show_balance()
    elif choice == '2':
        balance += deposit()
    elif choice == '3':
        balance -= withdraw()
    elif choice == '4':
        print("Thank you for using the ATM.")
        break
    else:
        print("Invalid option. Please try again.")
