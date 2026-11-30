<!-- This README is written with GPT Codex using deep context -->

# PlayMaze

PlayMaze is a terminal arcade written in Python for the CS 100H Roadmap Project. Players create an account, use credits to launch games, earn credits by answering Python trivia, and view the arcade's top scores.

## Features

- Account creation and login before entering the main menu.
- Three starting credits for each new account.
- A saved balance and win total for each account.
- A Python trivia activity that awards one credit per correct answer.
- A score screen showing up to ten players with at least one win.
- Three game selections: Binary Connect Four, Arithmetic Minesweeper, and 2048.

## Requirements

- Python 3
- A terminal that supports keyboard input and ANSI color codes

The project uses Python's standard library; no packages need to be installed.

## Run the Arcade

Open a terminal in the project folder and run:

```bash
python3 driver.py
```

On systems where `python` runs Python 3, this also works:

```bash
python driver.py
```

The first screen lets you log in, create an account, or exit. After logging in, the main menu shows your username, credit balance, and saved wins.

## Accounts and Credits

The account system is implemented in `accounts.py`. Account records are saved in `accounts.txt`, one account per line, using this format:

```text
username;password;balance;wins
```

For example, a new account starts with a balance of `3` and `0` wins. The file is created when the first account is made. Do not edit the number fields as text; balance and wins must be integers.

Launching a game costs one credit. The Clear and Exit options do not cost credits. The trivia option can be used to earn credits when the balance is low.

### Earn Credits with Python Trivia

Choose **Answer Questions: Get More Credits** from the main menu. The arcade reads questions from `trivia.txt` and randomly selects one. Each question has four numbered choices. Enter the number of your answer:

- A correct answer is shown in green and adds one credit to the signed-in account.
- After a correct answer, choose whether to try another question for another credit.
- A wrong answer is shown in red. Choose `y` to retry the same question or `n` to return to the main menu.
- Questions do not repeat during the same trivia visit.

Each line in `trivia.txt` contains six semicolon-separated fields: the question, four choices, and the correct choice number (`1` through `4`). Keep semicolons out of the question and choice text because they separate the fields.

```text
Question text;First choice;Second choice;Third choice;Fourth choice;2
```

The supplied file contains 20 beginner Python questions.

### Scores

Choose **Show Scores** from the main menu to see up to ten accounts with at least one saved win, ordered from most wins to fewest. The current account format stores a total win count, not the number of games played, so the leaderboard ranks by wins rather than calculating a win percentage.

Connect Four updates the signed-in account's win count when the target pattern is completed. Other games do not currently update the saved win count.

### Admin Menu

Choose **Admin Controls** and enter password `admin123`. This will allow the user to see the admin menu and can run input test cases to check if all cases are handled correctly. An empty return will return the user back to main menu


**Sample Tests:**

```text
    1: Game Engine
    2: Show High Scores
    3: Answer Questions: Get More Credits
    4: Admin Controls
    c: Clear
    x: Exit
    Invalid choice. Please try again

    PASS | Input: '1.0' | Expected: False | Actual: False

    Game Engine
    1: Binary Connect Four
    2: Arithmatic Minesweeper
    3: Typecasting 2048
    c: Clear
    x: Exit

    PASS | Input: 'Binary Connect Four' | Expected: True | Actual: True
```

## Games

### Binary Connect Four

Players 1 and 2 cooperate as the red team. The computer drops a random yellow bit before each player's turn, so the sequence is computer, Player 1, computer, Player 2, and so on. Yellow bits count toward the target pattern too; a random computer move can help complete it or make it harder to build.

At the start of a round, the game displays a decimal number from 0 to 15 and its four-bit binary representation. Players take turns choosing a column and entering a bit (`0` or `1`). The team wins when any four connected board entries spell the target bits horizontally, vertically, or diagonally. The pattern can read in either direction. The game ends in a draw if the board fills first.

Enter `h` at either move prompt to see the instructions or `q` to leave the game.

### Arithmetic Minesweeper

Choose Easy (5 by 5), Medium (10 by 10), or Hard (15 by 15). Reveal every safe square without hitting a mine. A clue shows an arithmetic expression whose value is the number of nearby mines; for example, `2 * 2` represents four mines. The first reveal is always safe.

- Enter a coordinate such as `A1` to reveal a square.
- Enter `F A1` to flag or unflag a suspected mine.
- Enter `H` for instructions or `Q` to return to the arcade.

You win by revealing every safe square. Flags are reminders and do not count as revealed squares.

### Typecasting 2048

A Python twist on the classic 2048 puzzle game! Instead of standard numerical tiles, each tile is randomly assigned one of three data types: integers (int), floating-point numbers (float), or strings (str). Players must slide and merge tiles while navigating Python's type system. Tiles can only merge when both their numerical values and data types match. For example, `4` and `4.0` have the same numerical value but different data types, triggering a simulated TypeError and preventing the merge.

- Use `W`, `A`, `S`, or `D` to move tiles up, left, down, or right.
- Matching tiles of the same data type merge into a tile with double the value.
- Type mismatches trigger a simulated Python TypeError traceback, but the game continues without merging the tiles.

Enter Q to quit the game. How high can you score before running out of valid moves?

## Project Files

Note: Make sure all files are in same folder or directory. 
Run driver.py as that is the starting point of the program

```text
driver.py       Main menus, game selection, trivia, and score display
accounts.py     Account creation, login, file storage, and account updates
accounts.txt    Saved account records (created when an account is made)
trivia.txt      Beginner Python multiple-choice questions
Connect4.py     Cooperative binary Connect Four
minesweeper.py  Arithmetic Minesweeper
game2048.py     2048 board demonstration
README.md       Project documentation
```

The driver and each game are separate Python modules. `accounts.update_account()` is the shared function for saving credit changes and adding wins.

## Computer Science Concepts

The project demonstrates:

- Variables, numbers, strings, and Boolean values.
- Lists and nested lists for game boards and trivia questions.
- Loops and conditionals for menus, validation, and game rules.
- Functions and modules for organizing the arcade.
- Dictionaries for menu choices and account records.
- Random selection for trivia and game elements.
- File input and output for saved accounts and loaded questions.

## Team

This project was created for the NJIT FA26 CS100H03 Roadmap Project by Group 3.

- **Jennifer Nguyen** - Minesweeper implementation and flowchart; function breakdown and AI/resources documentation. Wrote documentation and code.
- **Suditi Choudhury** - 2048 implementation and flowchart; function breakdown and test plan. Wrote documentation and code.
- **Harshil Shah** - Main driver and menus, account and credit integration, administrative menu, input-validation tests, and Connect Four flowchart. Contributed mainly to coding.

## AI Use Statement

The ChatGPT AI model was used as a supporting tool while developing the project, and it explained Python concepts as well as guided us when writing the README. The explanations were compared to the program, and we changed our approach until the team could understand what the AI was doing and why. AI was useful for identifying edge cases that we overlooked and writing test cases for the admin test program. Our team wrote the core game logic and made the final decisions about how each feature should work.

## Repository

[CS100 Roadmap Project on GitHub](https://github.com/HS0524/CS100-Roadmap-Project-)
