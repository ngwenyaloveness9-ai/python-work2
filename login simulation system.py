def login_system():
    # Declare correct username and password
    correct_username = "admin"
    correct_password = "12345"

    # Allow only 3 attempts
    attempts = 3

    while attempts > 0:
        try:
            print("\n=== Login System ===")
            username = input("Enter username: ").strip()
            password = input("Enter password: ").strip()

            # Check credentials
            if username == correct_username and password == correct_password:
                print("\n Login successful! Welcome,", username)
                break
            else:
                attempts -= 1
                print(f" Incorrect username or password. You have {attempts} attempt(s) left.")

                if attempts == 0:
                    print("\n Too many failed attempts. Access denied.")
                    break

        except KeyboardInterrupt:
            print("\n\n Program interrupted by user. Exiting safely...")
            break

        except Exception as e:
            print(f"\n An unexpected error occurred: {e}")
            print("Please try again.\n")

# Run the login system
login_system()
