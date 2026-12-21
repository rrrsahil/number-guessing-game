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

# ---------- Shared game logic (used by this CLI and by app.py) ----------
MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_ATTEMPTS = 10

HINTS = {"high": "Lower number please!", "low": "Higher number please!"}


def generate_secret_number():
    """Return a random number in the game range."""
    return random.randint(MIN_NUMBER, MAX_NUMBER)


def is_valid_guess(guess):
    """Return True if the guess is inside the game range."""
    return MIN_NUMBER <= guess <= MAX_NUMBER


def check_guess(guess, secret_number):
    """Compare a guess with the secret: "high", "low" or "correct"."""
    if guess > secret_number:
        return "high"
    if guess < secret_number:
        return "low"
    return "correct"


# ---------- Command-line game ----------
def main():
    secret_number = generate_secret_number()
    total_guesses = 0

    print("===== NUMBER GUESSING GAME =====")
    print(f"Guess a number between {MIN_NUMBER} and {MAX_NUMBER}")
    print(f"You have {MAX_ATTEMPTS} attempts.")

    # Continue until the user guesses correctly or runs out of attempts
    while total_guesses < MAX_ATTEMPTS:
        try:
            user_guess = int(input("\nEnter your guess: "))
        except ValueError:
            print("Invalid input! Please enter a valid integer.")
            continue
        except (EOFError, KeyboardInterrupt):
            print("\nGame closed.")
            return

        # Invalid guesses do not count as attempts
        if not is_valid_guess(user_guess):
            print(f"Please enter a number between {MIN_NUMBER} and {MAX_NUMBER}.")
            continue

        total_guesses += 1
        result = check_guess(user_guess, secret_number)

        if result == "correct":
            print("\nCongratulations! You guessed it correctly!")
            print(f"Secret Number: {secret_number}")
            print(f"Total Attempts: {total_guesses}")
            return

        print(HINTS[result])
        print(f"Attempts remaining: {MAX_ATTEMPTS - total_guesses}")

    print("\nGame Over!")
    print(f"The correct number was: {secret_number}")
    print(f"You used all {total_guesses} attempts.")


if __name__ == "__main__":
    main()