import minesweeper  # connect to the Minesweeper program
import game2048     # connect to the 2048 game program
import Connect4     # connect to the Connect4 program
import accounts     # account creation, login, and saved player information

import os           # Used for clearing terminal for readability 
import sys          # Used to terminate program
import random       # Used for randomly selecting triva questions

# Color Scheme
GREEN = "\033[92m"                  # Menu headers and accepted messages
RED = "\033[91m"                    # Error and invalid messages
BLUE = "\033[38;2;135;206;235m"     # Input prompts
ORANGE = "\033[38;2;255;165;0m"     # Input response
RESET = "\033[0m"                   # Reset to default

def end_game():
    """Terminate Program"""
    print(f"{GREEN}\nProgram Terminated, Thanks For Playing{RESET}")
    sys.exit()


def clear_terminal():
    """Clears the terminal when called"""
    os.system("cls" if os.name == "nt" else "clear")


def blue_input(prompt):
    """Display prompt in blue and typed input in orange"""
    user_input = input(f"{BLUE}{prompt}{ORANGE}").strip()
    print(RESET, end="")
    return user_input


def red_print(message):
    """Display errors and invalid messages in red"""
    print(f"{RED}{message}{RESET}")

def blue_print(message):
    """print in blue"""
    print(f"{BLUE}{message}{RESET}")


TRIVIA_FILE = os.path.join(os.path.dirname(__file__), "trivia.txt")


def load_trivia_questions():
    """Read trivia questions from the text file"""
    questions = []

    try:
        file = open(TRIVIA_FILE, "r", encoding="utf-8")
    except FileNotFoundError:
        red_print("Trivia question file was not found")
        return questions

    for line in file:
        
        fields = line.strip().split(";") # Each trivia row stores one question, four choices, and an answer number

        # Keep only rows that point to one of the four displayed choices
        if len(fields) == 6:
            if fields[5] in ("1", "2", "3", "4"):
                questions.append(fields)

    file.close() # close the fgil 
    return questions


def add_credits():
    """Ask Python trivia questions and add one credit for each correct answer"""
    questions = load_trivia_questions()

    if len(questions) == 0:
        red_print("No trivia questions are available.")
        return

    while len(questions) > 0:
        
        # Remove selected questions so they do not repeat if more credits want to be added
        question = random.choice(questions)
        questions.remove(question)

        # Question print structure
        print(f"\n{GREEN}Python Trivia{RESET}")
        print(question[0])
        print("1. " + question[1])
        print("2. " + question[2])
        print("3. " + question[3])
        print("4. " + question[4])

        got_question_right = False # Flag for correct or incorrect

        while got_question_right == False:
            answer = blue_input("Choose an answer (1-4) or q to quit: ").lower() # Ask input

            # If answer is not any of the choices, prompt to select a choice
            if answer not in ("1", "2", "3", "4","q"):
                red_print("Please choose an answer from 1 to 4")
                continue

            if(answer == 'q'):
                return
            
                # If user choice is the answrr, add balance
            if answer == question[5]:
                # Save the new balance so it remains after the program closes
                current_balance = accounts.current_account["balance"]
                
                new_balance = current_balance + 1    # Increment balance by one

                # use update_account function to update the current balance in file to the new balance
                accounts.update_account(
                    accounts.current_account["username"],
                    new_balance=new_balance,
                )

                print(f"{GREEN}Correct! One credit was added to the account{RESET}")
                got_question_right = True
            
            else:
                
                # print in red and prompt for a try again
                red_print("Incorrect")

                while True:
                    try_again = blue_input("Try this question again? (y/n): ").lower()

                    if try_again == "y":
                        break
                    elif try_again == "n":
                        return
                    else:
                        print("Please enter y or n")

                # double check
                if try_again == "y":
                    continue

        
    print("You have answered all available questions") # if not questions reamin


def show_scores():
    """Display up to ten users with the most wins"""
    saved_accounts = accounts.load_accounts()
    players = []

    for username in saved_accounts:
        wins = saved_accounts[username]["wins"]

        # Only players with at least one recorded win appear on the score list
        if wins > 0:
            players.append((username, wins))


    # Put the player with the most wins first in the list
    # Move the player with more wins ahead of the current position
    for first_position in range(len(players)):
        for next_position in range(first_position + 1, len(players)):
            if players[next_position][1] > players[first_position][1]:
                saved_player = players[first_position]
                players[first_position] = players[next_position]
                players[next_position] = saved_player

    print(f"\n{GREEN}Top Players{RESET}")

    # If no accounts, print this and return
    if len(players) == 0:
        print("No players have won a game yet")
        return

    # Loop through players and check username and win counts and display
    place = 1
    for username, wins in players:
        if place > 10:
            break
        print(str(place) + ". " + username + " - " + str(wins) + " wins")
        place = place + 1


def test_menu_template(menu_function, test_input, expected_result):
    """Run a menu test and print PASS in green or FAIL in red."""

    result = menu_function(test_input)
    status = result == expected_result

    if status:
        message = f"{GREEN}PASS{RESET}"
    else:
        message = f"{RED}FAIL{RESET}"

    print(
        f"{message} | "
        f"Input: {BLUE}{test_input!r}{RESET} | "
        f"Expected: {expected_result} | "
        f"Actual: {result}"
    )

    return status


def admin_run_test():
    # copy original functions here so it does not freeze the program after 
    # running validation tests and can restore after completion
    original_functions = {} 
    
    for key in FUNCTIONS:
        original_functions[key] = FUNCTIONS[key]["func"]

    original_games = {}
    for key in GAMES:
        original_games[key] = GAMES[key]["func"]

    try:
        # Replace actions temporarily so no games launch during tests
        FUNCTIONS["1"]["func"] = lambda: None
        FUNCTIONS["2"]["func"] = lambda: None
        FUNCTIONS["3"]["func"] = lambda: None
        FUNCTIONS["c"]["func"] = lambda: None
        FUNCTIONS["x"]["func"] = lambda: None

        GAMES["1"]["func"] = lambda: None
        GAMES["2"]["func"] = lambda: None
        GAMES["3"]["func"] = lambda: None

        # Test main menu
        test_menu_template(show_main_menu, "1", True)
        test_menu_template(show_main_menu, "2", True)
        test_menu_template(show_main_menu, "3", True)
        test_menu_template(show_main_menu, "game engine", True)
        test_menu_template(show_main_menu, " 1 ", True)
        test_menu_template(show_main_menu, "Show High Scores", True)
        test_menu_template(show_main_menu, "Answer Questions: Get More Credits", True)
        test_menu_template(show_main_menu, "c", True)
        test_menu_template(show_main_menu, "x", True)
        test_menu_template(show_main_menu, "Exit", True)

        # Invalid main menu inputs
        test_menu_template(show_main_menu, "invalid", False)
        test_menu_template(show_main_menu, "99", False)
        test_menu_template(show_main_menu, "-1", False)
        test_menu_template(show_main_menu, "Game", False)
        test_menu_template(show_main_menu, "engine", False)
        test_menu_template(show_main_menu, "", False)
        test_menu_template(show_main_menu, "1.0", False)
        test_menu_template(show_main_menu, "None", False)

        # Test game menu
        test_menu_template(show_game_menu, "1", True)
        test_menu_template(show_game_menu, "3", True)
        test_menu_template(show_game_menu, "x", True)
        test_menu_template(show_game_menu, "c", True)
        test_menu_template(show_game_menu, "Binary Connect Four", True)
        test_menu_template(show_game_menu, "2", True)
        test_menu_template(show_game_menu, "Arithmatic minesweeper", True)
        test_menu_template(show_game_menu, "Typecasting 2048", True)

        # Invalid game menu inputs
        test_menu_template(show_game_menu, "invalid", False)
        test_menu_template(show_game_menu, "-1", False)
        test_menu_template(show_game_menu, "Connect", False)
        test_menu_template(show_game_menu, "Mine", False)
        test_menu_template(show_game_menu, "", False)
        test_menu_template(show_game_menu, " ", False)
        test_menu_template(show_game_menu, "1.0", False)
        test_menu_template(show_game_menu, "abc123", False)
    finally:
        for key in original_functions:
            FUNCTIONS[key]["func"] = original_functions[key]

        for key in original_games:
            GAMES[key]["func"] = original_games[key]
    

# A dictionary containing the name and the function reference for game storage
# When adding games please follow the function naming convention for clear code
# "{menu number}": {"name": "{game name}", "func": {gameRef.function}},
GAMES = {
    
    "1": {"name": "Binary Connect Four", "func": Connect4.play_game},
    "2": {"name": "Arithmatic Minesweeper", "func": minesweeper.play_game},
    "3": {"name": "Typecasting 2048", "func": game2048.play_game},
    "c": {"name": "Clear", "func": clear_terminal},
    "x": {"name": "Exit", "func": end_game},
}


def show_game_menu(test_input=None):
    """
    Runs the continuous terminal menu loop for the game selection menu.

    This function dynamically displays available game options from the global
    GAMES dictionary and accepts user input through the command line. It matches
    the input to game names or numbers and executes the corresponding function if
    a valid option is selected.

    Returns -> None: This function exits the loop and returns if the user presses
    Enter without a choice, otherwise it runs until a valid game completes
    """
    while True:
        print(f"{GREEN}\nGame Engine{RESET}")

        for number, game_data in GAMES.items():
            print(f"    {number}: {game_data['name']}")

        # If test input is filled run the test, else prompt input from user
        if test_input is not None:
            choice = str(test_input).strip()
        else:
            choice = blue_input("Select a game (or press Enter to return): ")

        if choice == "":
            if test_input is not None:
                return False
            clear_terminal()
            return

        selected_game = None

        for number, game_data in GAMES.items():
            if choice == number or choice.casefold() == game_data["name"].casefold():
                
                selected_game = game_data
                break

        if selected_game is not None:
           
            # During testing, validate only; do not launch the game.
            if test_input is not None:
                return True

            # Clear and Exit do not use credits, but each actual game costs one
            if selected_game["name"] == "Clear":
                selected_game["func"]()
            
            elif selected_game["name"] == "Exit":
                selected_game["func"]()

            # check current user balance, decrement and update balance in file and run game 
            elif accounts.current_account["balance"] > 0:
                # Update the saved account before starting the selected game
                new_balance = accounts.current_account["balance"] - 1
                accounts.update_account(
                    accounts.current_account["username"],
                    new_balance=new_balance,
                )
                print("\n\n\n\n\n") # Creates space when transitioning from driver
                selected_game["func"]() # execute dictionary function
            else:

                # Print this if too low credits
                red_print("Not enough credits to play, recharge through main menu")
        else:
            # Print this if choice doesnt exists
            red_print("That game is not available yet")

            if test_input is not None:
                return False


ADMIN = {
    "1": {"name": "Test Menu Inputs", "func": admin_run_test},
    "c": {"name": "Clear", "func": clear_terminal},
    "x": {"name": "Exit", "func": end_game},
    # "5": {"name": "Game 5",       "func": play_game_5},
}


def show_admin_menu():
    """
    Runs the continuous terminal menu loop for Admin.

    This function displays a command-line menu by dynamically iterating through
    a global dictionary of options and names. It accepts user input, validates it
    against the available numbers or names and executes the corresponding function.

    Returns -> None: This function runs with password and does not return a value
    """

    # define the admin menu password
    adminPass = "admin123"
    password = blue_input("Enter admin password: ") # prompt in blue

    clear_terminal() # clear terminal

    if password != adminPass:
        red_print("password invalid")
        return

    while password == adminPass:
        print(f"{GREEN}\nAdmin Menu\n{RESET}")

        # Loop and display admin options from dictionary
        for number, option_data in ADMIN.items():
            name = option_data["name"]
            print(f"{number}: {name}")

        choice = blue_input("\nSelect an option (Enter to Return): ")

        selected_option = None

        if(choice == ''):
            return

        # Loop through values in FUNCTIONS dictionary and determine execution
        for number, option_data in ADMIN.items():
            if choice == number or choice.casefold() == option_data["name"].casefold():
                selected_option = option_data
                break

        # Run the chosen function
        if selected_option:
            selected_option["func"]()  # Add () to execute the stored function
        else:
            red_print("\n Invalid choice. Please try again")


# A dictionary containing the name and the function reference for game storage
# When adding menu items please follow the function naming convention for clear code
# "{menu number}": {"name": "{item name}", "func": {function}},
FUNCTIONS = {
    "1": {"name": "Game Engine", "func": show_game_menu},
    "2": {"name": "Show High Scores", "func": show_scores},
    "3": {
        "name": "Answer Questions: Get More Credits",
        "func": add_credits,
    },
    "4": {
        "name": "Admin Controls",
        "func": show_admin_menu,
    },
    "c": {"name": "Clear", "func": clear_terminal},
    "x": {"name": "Exit", "func": end_game},
}


def show_main_menu(test_input=None):
    """Display the main menu or test a single input."""

    while True:
        print(f"{GREEN}\nPlayMaze OS\n{RESET}")

        if accounts.current_account is not None:
            # Show the signed-in user's latest saved account totals
            blue_print("User: " + accounts.current_account["username"])
            blue_print("Balance: " + str(accounts.current_account["balance"]) + " credits")
            blue_print("Wins: " + str(accounts.current_account["wins"]) + "\n")

        for number, option_data in FUNCTIONS.items():
            print(f"{number}: {option_data['name']}")

        if test_input is not None:
            choice = str(test_input).strip()
        else:
            choice = blue_input("Select an option: ")

        selected_option = None

        for number, option_data in FUNCTIONS.items():
            if choice == number or choice.casefold() == option_data["name"].casefold():
                selected_option = option_data
                break

        if selected_option is not None:
            # During testing, validate only; do not execute the action.
            if test_input is not None:
                return True

            selected_option["func"]()
        else:
            red_print("Invalid choice. Please try again") # choice doesnt exist

            if test_input is not None:
                return False


if __name__ == "__main__":
    
    # Run account_access function first which prompt to create account or login, 
    # only once that is completed, run the driver
    if accounts.account_access() == True:
        show_main_menu()
