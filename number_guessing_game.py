"""
==========================================
      NUMBER GUESSING GAME
==========================================

GAME INSTRUCTIONS:
1. The computer will generate a random number between 1 and 100.
2. Your task is to guess the correct number.
3. If your guess is too high, the computer will say "Lower number please!"
4. If your guess is too low, the computer will say "Higher number please!"
5. You will get a limited number of attempts to guess the number.
6. Each valid guess will count as one attempt.
7. Invalid inputs will not count as attempts.
8. Guess the correct number before running out of attempts to win.
9. Your final score will depend on the number of attempts used.
10. Good luck and have fun!

==========================================
             GAME STARTS
==========================================
"""

import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

# Initialize game variables
user_guess = -1
total_guesses = 0
maximum_attempts = 10

print("===== NUMBER GUESSING GAME =====")
print("Guess a number between 1 and 100")
print(f"You have {maximum_attempts} attempts.")

# Continue until the user guesses correctly or runs out of attempts
while user_guess != secret_number and total_guesses < maximum_attempts:

    try:
        user_guess = int(input("\nEnter your guess: "))

        # Validate the input range
        if user_guess < 1 or user_guess > 100:
            print("Please enter a number between 1 and 100.")
            continue

        # Count valid guesses
        total_guesses += 1

        # Compare user's guess with the secret number
        if user_guess > secret_number:
            print("Lower number please!")

        elif user_guess < secret_number:
            print("Higher number please!")

        else:
            print(f"\nCongratulations! You guessed it correctly!")
            print(f"Secret Number: {secret_number}")
            print(f"Total Attempts: {total_guesses}")

        # Display remaining attempts
        if user_guess != secret_number:
            remaining_attempts = maximum_attempts - total_guesses
            print(f"Attempts remaining: {remaining_attempts}")

    except ValueError:
        print("Invalid input! Please enter a valid integer.")

# Display game over message
if user_guess != secret_number:
    print("\nGame Over!")
    print(f"The correct number was: {secret_number}")
    print(f"You used all {total_guesses} attempts.")
