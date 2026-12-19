# 🎯 Number Guessing Game

A simple and interactive **Number Guessing Game** developed using Python. The computer generates a random number between 1 and 100, and the player must guess the correct number within a limited number of attempts.

The game provides hints to help the player, indicating whether the guessed number is too high or too low.

## 📑 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Game Rules](#-game-rules)
- [Technologies Used](#-technologies-used)
- [Installation and Setup](#-installation-and-setup)
- [How to Play](#-how-to-play)
- [Project Structure](#-project-structure)
- [Future Improvements](#-future-improvements)
- [License](#-license)
- [Author](#-author)

## 📌 Overview

The Number Guessing Game is a beginner-friendly Python project that demonstrates fundamental programming concepts through a simple command-line game.

At the beginning of each game, the computer randomly selects a secret number between 1 and 100. The player gets 10 attempts to guess the correct number.

After each valid guess, the game provides a hint:

- **Too High:** The player needs to guess a lower number.
- **Too Low:** The player needs to guess a higher number.
- **Correct Guess:** The player wins the game.

The game also handles invalid inputs without reducing the available attempts.

## ✨ Features

- 🎲 Random number generation between 1 and 100.
- 🔢 Limited gameplay with 10 attempts.
- 💡 Helpful hints for higher and lower guesses.
- 🛡️ Input validation for invalid entries.
- 🔄 Invalid inputs do not consume attempts.
- 🏆 Win detection when the correct number is guessed.
- ❌ Game Over message when all attempts are used.
- 📊 Displays the total attempts used after winning.

## 🎮 Game Rules

1. The computer randomly generates a number between 1 and 100.
2. The player must guess the secret number.
3. A maximum of 10 valid attempts are allowed.
4. If the guess is too high, the game displays **"Lower number please!"**
5. If the guess is too low, the game displays **"Higher number please!"**
6. If the guess is correct, the player wins.
7. Numbers outside the 1–100 range are rejected.
8. Non-integer inputs are rejected.
9. Invalid inputs do not count as attempts.
10. The game ends when the player guesses correctly or uses all 10 attempts.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| `random` module | Generates the secret number |
| `while` loop | Controls the game flow |
| `if-elif-else` | Compares the player's guess |
| `try-except` | Handles invalid input |
| `input()` | Accepts player guesses |

## 🚀 Installation and Setup

### Prerequisites

- Python 3.x installed on your system.
- Git installed (optional, for cloning the repository).

### 1. Clone the Repository

```bash
git clone https://github.com/rrrsahil/number-guessing-game.git
```

### 2. Navigate to the Project Directory

```bash
cd number-guessing-game
```

### 3. Run the Python Program

```bash
python number_guessing_game.py
```

**Note:** On some systems, you may need to use `python3` instead of `python`.

## 🕹️ How to Play

1. Run the Python program.
2. Read the game instructions displayed in the terminal.
3. Enter an integer between 1 and 100.
4. Follow the hints provided by the computer.
5. Continue guessing until you find the correct number or run out of attempts.

## 📂 Project Structure

```text
number-guessing-game/
│
├── number_guessing_game.py
├── README.md
└── LICENSE
```

## 🔮 Future Improvements

- Add difficulty levels (Easy, Medium, and Hard).
- Allow players to restart the game without rerunning the program.
- Add a scoring system based on attempts remaining.
- Track the player's best score.
- Add input hints and improved user interaction.
- Implement a graphical user interface (GUI).

## 📄 License

This project is licensed under the [MIT License](LICENSE).

## 👨‍💻 Author

**Alok Pandit**

GitHub: [Alok Pandit](https://github.com/rrrsahil)

If you find this project useful, consider giving it a ⭐ on GitHub!