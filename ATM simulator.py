# ATM Simulator with PIN verification and error handling

# Set up initial details
correct_pin = "1234"
balance = 1000.0  # starting balance
attempts = 3

# Allow up to 3 attempts for PIN entry
while attempts > 0:
    pin = input("Enter your 4-digit PIN: ")

    if pin == correct_pin:
        print("\n PIN accepted. Welcome to your account!")

        # ATM Menu Loop
        while True:
            print("\n=== ATM MENU ===")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")

            choice = input("Please choose an option (1-4): ")

            # Check Balance
            if choice == "1":
                print(f"\n Your current balance is: R{balance:.2f}")

            # Deposit Money
            elif choice == "2":
                try:
                    deposit = float(input("Enter amount to deposit: R"))
                    if deposit <= 0:
                        print(" Please enter an amount greater than zero.")
                    else:
                        balance += deposit
                        print(f"Deposit successful! New balance: R{balance:.2f}")
                except ValueError:
                    print(" Invalid amount. Please enter a number.")

            # Withdraw Money
            elif choice == "3":
                try:
                    withdraw = float(input("Enter amount to withdraw: R"))
                    if withdraw <= 0:
                        print(" Please enter an amount greater than zero.")
                    elif withdraw > balance:
                        print("Insufficient funds.")
                    else:
                        balance -= withdraw
                        print(f" Withdrawal successful! New balance: R{balance:.2f}")
                except ValueError:
                    print(" Invalid amount. Please enter a number.")

            # Exit
            elif choice == "4":
                print("\n Thank you for using the ATM. Goodbye!")
                break

            else:
                print(" Invalid option. Please choose between 1 and 4.")
        break  # exit outer loop once logged in

    else:
        attempts -= 1
        print(f" Incorrect PIN. You have {attempts} attempt(s) left.\n")

# If all attempts are used up
if attempts == 0:
    print(" Your card has been blocked due to too many incorrect attempts.")
