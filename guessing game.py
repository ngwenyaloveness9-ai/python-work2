import random

# Number Guessing Game with Error Handling

# Pick a random number between 0 and 10
secret_number = random.randint(0, 10)

try:
    # Ask the user to guess the number
    guess = int(input("Guess a number between 0 and 10: "))

    # Check if the guess matches
    if guess == secret_number:
        print(" Numbers Match! You guessed it right!")
    elif guess > secret_number:
        print("Your chosen number is too high.")
    else:
        print("Your chosen number is too low.")

# Handle invalid (non-integer) inputs
except ValueError:
    print(" Error: Please enter a valid integer between 0 and 10.")
