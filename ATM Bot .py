import random

CORRECT_PIN = "1234"
MAX_PIN_ATTEMPTS = 3

def check_pin():
    for attempt in range(MAX_PIN_ATTEMPTS):
        pin = input("Enter 4-digit PIN: ")
        if pin == CORRECT_PIN:
            print("PIN correct!")
            return True
        remaining = MAX_PIN_ATTEMPTS - attempt - 1
        print(f"Wrong PIN. {remaining} attempt(s) left.")
    print("Card blocked. Too many wrong attempts.")
    return False

def get_amount(prompt):
    try:
        amount = int(input(prompt))
        if amount <= 0:
            print("Amount must be greater than 0.")
            return None
        return amount
    except ValueError:
        print("Invalid input. Please enter a number.")
        return None

def withdraw(balance):
    amount = get_amount("How much to withdraw: ")
    if amount is None:
        return balance
    if amount > balance:
        print("Insufficient funds.")
    else:
        balance -= amount
        print(f"Withdrawn: ${amount}. Remaining balance: ${balance}")
    return balance

def deposit(balance):
    amount = get_amount("How much to deposit: ")
    if amount is None:
        return balance
    balance += amount
    print(f"Deposited: ${amount}. New balance: ${balance}")
    return balance

def main():
    balance = random.randint(0, 1000000)

    if not check_pin():
        return

    while True:
        print("\n1. Withdraw")
        print("2. Deposit")
        print("3. Check Balance")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            balance = withdraw(balance)
        elif choice == "2":
            balance = deposit(balance)
        elif choice == "3":
            print(f"Your balance: ${balance}")
        elif choice == "4":
            print("Thank you for using the ATM!")
            break
        else:
            print("Invalid choice. Please enter 1-4.")

main()