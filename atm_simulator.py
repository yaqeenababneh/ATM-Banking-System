import time
import threading
import os

# --- Configuration ---
Account_Balance = 1000.0
stop_timer_event = threading.Event()

def show_menu():
    """Displays the main menu options."""
    time.sleep(1)
    print("\n" + "="*30)
    print("      ATM MAIN MENU")
    print("="*30)

def timeout_monitor(timeout=120):
    """Monitors session duration and terminates if limit is exceeded."""
    start = time.time()
    while not stop_timer_event.is_set():
        if time.time() - start > timeout:
            print("\n!!! TIME IS UP !!!")
            print("Your session has timed out.")
            os._exit(0)
        time.sleep(1)

def correct_pass(name, password2):
    """Validates user credentials."""
    user_name = "yaqeen ababneh"
    password = "yaqeen1234()@#"
    return name == user_name and password2 == password

def deposit(prompt):
    """Handles deposit logic with input validation."""
    global Account_Balance
    while True:
        try:
            amount = float(input(prompt))
            if amount <= 0:
                print("Invalid amount. Enter a positive value.")
            elif amount % 5 != 0:
                print("Invalid amount. Must be a multiple of 5.")
            elif amount > 500:
                print("Deposit failed. Max amount is $500.")
            else:
                Account_Balance += amount
                print(f"Deposit successful. New balance: ${Account_Balance:,.2f}")
                break
        except ValueError:
            print("Invalid input! Please enter a numeric amount.")

def withdraw(prompt):
    """Handles withdrawal logic with safety checks."""
    global Account_Balance
    while True:
        try:
            amount = float(input(prompt))
            if amount % 5 != 0:
                print("Invalid amount. Must be a multiple of 5.")
            elif amount > Account_Balance:
                print("Exceeds available balance.")
            elif 0 < amount <= 500:
                Account_Balance -= amount
                print(f"Transaction completed. Withdrawn: ${amount:,.2f}")
                break
            else:
                print("Transaction limit exceeded. Max allowed: $500.")
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def balance_inquiry():
    """Displays the current account balance."""
    print(f"\nYour current balance is: ${Account_Balance:,.2f}")

def main():
    # Start the timeout thread
    t = threading.Thread(target=timeout_monitor, args=(120,), daemon=True)
    t.start()

    print("Hello, our valued client!")
    
    # Authentication loop
    for i in range(3):
        user_name = input("Enter your username: ")
        password = input("Enter your password: ")
        if correct_pass(user_name, password):
            print("Access granted!")
            stop_timer_event.set()
            break
        else:
            print(f"Incorrect. {2-i} attempts remaining.")
    else:
        print("\nMaximum attempts reached. Session terminated.")
        return

    # Main application loop
    while True:
        show_menu()
        print("1. Deposit\n2. Withdraw\n3. Balance Inquiry\n4. Exit")
        choice = input("Choose (1-4): ")
        
        if choice == '1':
            deposit("Enter amount to deposit: ")
        elif choice == '2':
            withdraw("Enter amount to withdraw (Max 500$): ")
        elif choice == '3':
            balance_inquiry()
        elif choice == '4':
            print("Thank you for using our ATM service. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
