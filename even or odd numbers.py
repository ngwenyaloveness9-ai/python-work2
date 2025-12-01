# Program to check if a number is even or odd with error handling

try:
    # Take input from user
    num = int(input("Enter an integer: "))

    # Check if even or odd
    if num % 2 == 0:
        print(f"{num} is an even number.")
    else:
        print(f"{num} is an odd number.")

# Handle error if input is not an integer
except ValueError:
    print("Error: Please enter a valid integer number.")
