def show_balance(balance):
    print(f"Your current balance is ₹{balance:.2f}")

def deposit():
    try:
        amount = float(input("Enter amount to deposit: "))
    except ValueError:
        print("Please enter a valid number.")
        return 0
    if amount > 0:
        return amount
    else:
        print("Deposit amount must be greater than 0.")
        return 0

def withdraw(balance):
    try:
        amount = float(input("Enter amount to Withdraw: "))
    except ValueError:
        print("Please enter a valid number.")
        return 0
    if amount <= 0:
        print("Amount must be greater than 0.")
        return 0
    elif amount <= balance :
        return amount
    else:
        print("Insufficient balance.")
        return 0

def main():
    balance = 0.0
    is_running = True

    while is_running:
        print("#"*21)
        print("-- Banking program --")
        print("#"*21)
        print("1. Show Balance \n2. Deposit \n3. Withdraw \n4. Exit")
        print("#"*21)
        choice = input("Enter Your choice (1-4): ")
        print()
        match choice:
            case '1':
                show_balance(balance)
            case '2':
                balance += deposit()
            case '3':
                balance -= withdraw(balance)
            case '4':
                is_running = False
            case _:
                print(f"'{choice}' is an invalid choice. Please enter a number between 1 and 4.")
        print()
    print("=" * 30)
    print("Thank you for banking with us!")
    print("=" * 30)

if __name__ == '__main__':
    main()