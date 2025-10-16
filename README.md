
# Rock Paper Scissors Game

This project implements a simple game of **Rock Paper Scissors** with an object-oriented approach. The game allows a human player to play against various types of computer players, each using a different strategy.

## Features

- **Four types of players:**
  - **RockPlayer:** Always plays "rock".
  - **RandomPlayer:** Chooses a random move each round.
  - **ReflectPlayer:** Mimics the opponent's move from the previous round.
  - **CyclePlayer:** Cycles through "rock", "paper", and "scissors".
  - **HumanPlayer:** Allows the user to input their move.

- **Game flow:**
  - The game plays multiple rounds, tracking each player's score.
  - At the end of each round, the result is displayed (who wins or if it's a tie).
  - The final score is displayed after all rounds.

- **Input validation:**
  - If the human player inputs an invalid move (e.g., "roxk"), the game asks them to try again until a valid move is provided.
  - The game also allows players to exit anytime by typing `exit`.

---

## How to Run the Game

1. **Clone the Repository (or Download the File):**
   - You can clone the project using Git:
     ```bash
     git clone <repository_url>
     ```
   - Or simply download the file and place it in your preferred directory.

2. **Run the Game:**
   - The game is written in Python. You can run the game using Python 3.
   - Open your terminal and navigate to the project directory. Then, run the following command:
     ```bash
     python rps_game.py
     ```

3. **Gameplay Instructions:**
   - The game will ask the human player to choose their move: `rock`, `paper`, or `scissors`.
   - The game will randomly choose one of the four computer players, and the match will proceed.
   - After each round, the winner is displayed, along with the updated score.
   - Type `exit` anytime to quit the game.

---

## Code Structure

The code is divided into several classes:

### 1. **Player Class**
   - Base class for all players. Contains the moves list and methods for setting and remembering moves.

### 2. **HumanPlayer Class**
   - Subclass of `Player`. Allows the user to input their move through the terminal.

### 3. **RandomPlayer Class**
   - Subclass of `Player`. Chooses a random move each round.

### 4. **ReflectPlayer Class**
   - Subclass of `Player`. Mimics the opponent's move from the previous round.

### 5. **CyclePlayer Class**
   - Subclass of `Player`. Cycles between the moves: `rock`, `paper`, and `scissors`.

### 6. **RockPlayer Class**
   - Subclass of `Player`. Always plays `rock`.

### 7. **Game Class**
   - Manages the game flow, tracks scores, and determines the winner of each round.

---

## Example Gameplay

```text
=== Game Start ===
Type 'exit' anytime to quit.

How many rounds? > 3

Round 1
You played: rock
Computer played: paper
Computer wins!
Score: You (0) - Computer (1)

Round 2
You played: paper
Computer played: rock
You win!
Score: You (1) - Computer (1)

Round 3
You played: scissors
Computer played: scissors
Tie!
Score: You (1) - Computer (1)

=== Final Result ===
It's a tie! (1 - 1)
```

---

## Requirements

- **Python 3.x**: The game is written in Python 3, so make sure you have it installed.
  - You can download it from the official website: [python.org](https://www.python.org/downloads/).

## License

This project is open-source and available under the [MIT License](LICENSE).
