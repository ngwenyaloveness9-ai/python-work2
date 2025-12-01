def simple_calculator():
    try:
        # Ask for user input
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))

        # Display operator choices
        print("\nChoose an operator:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        
        choice = input("Enter your choice (1/2/3/4): ")

        # Perform calculation
        if choice == '1':
            result = num1 + num2
            print(f"The result is: {result}")
        elif choice == '2':
            result = num1 - num2
            print(f"The result is: {result}")
        elif choice == '3':
            result = num1 * num2
            print(f"The result is: {result}")
        elif choice == '4':
            try:
                result = num1 / num2
                print(f"The result is: {result}")
            except ZeroDivisionError:
                print("Error: You cannot divide by zero!")
        else:
            print("Invalid operator choice. Please try again.")
    
    except ValueError:
        print("Error: Please enter valid numbers only.")

# Run the calculator
simple_calculator()
