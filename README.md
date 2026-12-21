# 🎯 Number Guessing Game

An interactive **Number Guessing Game** built with Python, featuring both a **Responsive Streamlit Web Application** and a classic **Command-Line Interface (CLI)** script.

## 🌐 Live Demo

🚀 **Try the Game Online:** [Number Guessing Game](https://number-guess-challenge.streamlit.app/)

Play the game directly in your browser — no installation required!

## 📸 Application Preview

![Number Guessing Game Demo](screenshots/game-demo.png)


## 📑 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Game Rules](#-game-rules)
- [Technologies Used](#-technologies-used)
- [Project Structure](#-project-structure)
- [Installation and Setup](#-installation-and-setup)
- [How to Play](#-how-to-play)
- [Future Improvements](#-future-improvements)
- [License](#-license)
- [Author](#-author)

## 📌 Overview

In this game, the computer randomly selects a secret integer between **1 and 100**, and the player must guess it within **10 attempts**. After each valid guess, dynamic **Higher / Lower** hints help narrow down the target number.

Both versions share the same game logic: it lives in `number_guessing_game.py`, and `app.py` imports it. This repository includes two ways to play:

- **Streamlit Web App (`app.py`):** The UI layer only. A responsive, desktop- and mobile-friendly web UI featuring custom CSS styling, Light/Dark theme switching, a mobile instructions modal (`?` info button and closeable popup), live heart counters, a dynamic Safe Zone range (`1–100`), guess history badges, and session Best Score tracking.
- **Terminal Script (`number_guessing_game.py`):** The core game logic plus a Python CLI game with strict input validation that ignores out-of-range or non-integer entries without deducting attempts.

## ✨ Features

- 🎲 **Random Number Generation:** Picks a secret integer between `1` and `100` at the start of every round.
- 🌓 **Light & Dark Mode Toggle:** Instant theme switcher built directly into the header.
- 📱 **Responsive Desktop & Mobile UI:** Adaptive layout with a dismissible **How to Play** popup modal and dedicated Best Score banner on mobile screens.
- ❤️ **Visual Attempt Counter:** Displays remaining attempts (`10 / 10`) alongside live heart indicators.
- ✅ **Dynamic Safe Zone Tracker:** Automatically narrows and displays the valid remaining range (`low–high`) after every guess.
- 🕒 **Guess History & Best Score:** Logs every guess with color-coded `Too High`, `Too Low`, or `Correct!` tags and tracks your fewest attempts (`Best Score`) in the session.
- 🛡️ **Robust Input Validation:** Prevents empty submissions in the web UI and safely handles non-integer or out-of-bounds (`< 1` or `> 100`) entries in the CLI without consuming attempts.
- 🔄 **Instant Restart:** Reset the secret number, history, and attempts anytime with a single click.

## 🎮 Game Rules

1. The computer randomly picks a secret number between **1 and 100**.
2. You get a maximum of **10 attempts** to guess the number.
3. If your guess is higher than the secret number, you receive a **"Lower Number Please!"** hint.
4. If your guess is lower than the secret number, you receive a **"Higher Number Please!"** hint.
5. Guess the correct number before running out of attempts to win.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core game logic and random number generation |
| Streamlit | Web application framework, state management (`st.session_state`), and forms |
| HTML5 & CSS3 | Custom theme tokens (Light/Dark), responsive mobile layout, and modal popup |
| `random` module | Generates the secret number (in `number_guessing_game.py`) |

## 📂 Project Structure

```text
number-guessing-game/
│
├── app.py                     # Streamlit Web UI (imports the game logic)
├── number_guessing_game.py    # Shared game logic + command-line (CLI) version
├── requirements.txt           # Python dependencies (streamlit)
├── README.md                  # Project documentation
└── LICENSE                    # MIT License
```

## 🧠 Shared Game Logic

`number_guessing_game.py` is the single source of truth for the rules:

| Name | What it does |
|---|---|
| `MIN_NUMBER`, `MAX_NUMBER`, `MAX_ATTEMPTS` | Number range and attempt limit |
| `generate_secret_number()` | Picks the secret number |
| `is_valid_guess(guess)` | Checks that a guess is in range |
| `check_guess(guess, secret_number)` | Returns `"high"`, `"low"` or `"correct"` |
| `HINTS` | Higher / Lower hint text |

The CLI game runs only when the file is executed directly, so importing it from `app.py` does not start a terminal game. Keep both files in the same folder.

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

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Game

**Option A — Run the Streamlit Web App:**

```bash
python -m streamlit run app.py
```

**Option B — Run the Terminal (CLI) Version:**

```bash
python number_guessing_game.py
```

**Note:** On some systems, you may need to use `python3` instead of `python`.

## 🕹️ How to Play

1. Launch the Streamlit web app (`app.py`) or run the terminal script (`number_guessing_game.py`).
2. Enter a number between **1 and 100** and press **Enter** or click **Submit Guess**.
3. Follow the **Higher / Lower** hints and check the **Current Safe Zone** to narrow down your next guess.
4. Find the secret number within **10 tries** to win, or click **Restart Game** to play again.

## 🔮 Future Improvements

- Add difficulty levels (Easy: `1–50`, Medium: `1–100`, Hard: `1–500`).
- Persist high scores across browser reloads using local storage or a lightweight database.
- Add optional sound effects for hints, wins, and game-over states.

## 📄 License

This project is licensed under the [MIT License](LICENSE).

## 👨‍💻 Author

**Alok Pandit**

GitHub: [@rrrsahil](https://github.com/rrrsahil)

---

If you find this project useful, consider giving it a ⭐ on GitHub!