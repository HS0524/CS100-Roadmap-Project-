# Binary Connect Four

import random     # used for random computer obstacle input
import accounts   # used to add a win to the win count

# Define num rows and columns
ROWS = 6
COLUMNS = 7

# ANSI coloring
RESET = "\033[0m"
BLUE = "\033[94m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
DIM = "\033[90m"
BRIGHT = "\033[1m"


def show_board(board, player, target, target_bits, computer_column, computer_bit):
    """Display the board, target number, and current player's turn."""
    print("\033[2J\033[H", end="")

    print(GREEN + "          \n\n\n\n\nBINARY CONNECT FOUR" + RESET)
    print("  Target number: " + BRIGHT + str(target) + RESET)
    print("  Target in 4-bit binary: " + BLUE + BRIGHT + target_bits + RESET)
    print()

    if (computer_column >= 0):
        print(
            "  Computer randomly dropped a "
            + YELLOW
            + str(computer_bit)
            + RESET
            + " in column "
            + str(computer_column + 1)
            + "."
        )
        print()

    print("      1   2   3   4   5   6   7")
    print(BLUE + "    +---+---+---+---+---+---+---+" + RESET)

    for row in range(ROWS):
        print("    " + BLUE + "|" + RESET, end="")

        for column in range(COLUMNS):
            cell = board[row][column]

            if cell is None:
                piece = DIM + "." + RESET
            else:
                owner = cell[0]
                bit = cell[1]

                if owner == "players":
                    piece = RED + BRIGHT + str(bit) + RESET
                else:
                    piece = YELLOW + BRIGHT + str(bit) + RESET

            print(" " + piece + " " + BLUE + "|" + RESET, end="")

        print()
        print(BLUE + "    +---+---+---+---+---+---+---+" + RESET)

    print() # New line
    print("  Type H for help or Q to quit.")
    print() # New line


def show_help():
    """Show the game instructions."""
    print() # New line

    # print help info
    print(GREEN + "BINARY CONNECT FOUR - HELP" + RESET)
    print("Players 1 and 2 work together as the red team.")
    print("The goal is to connect four bits in a row that spell the target.")
    print("Lines can go across, up and down, or diagonally.")
    print("The computer drops a random yellow bit before each player's turn.")
    print("Yellow computer bits count too, so they may help or block the target line.")
    print("First enter a column from 1 to 7, then enter a bit: 0 or 1.")
    print("Players take turns in order: Player 1, then Player 2, then Player 1.")
    print("Type H at either prompt to show these instructions.")
    print("Type Q at either prompt to quit.")
    print()


def has_binary_connect_four(board, target_bits):
    """Check for four bits spelling the target in any direction."""
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
    

    # Each direction is a change in row and column for the next space.
    # (0, 1) checks across, (1, 0) checks down,
    # (1, 1) checks down-right, and (1, -1) checks down-left.
    for row in range(ROWS):
        for column in range(COLUMNS):
            for direction_number in range(len(directions)):
                row_step = directions[direction_number][0]
                column_step = directions[direction_number][1]

                # Find where the fourth space would be in this direction.
                end_row = row + 3 * row_step
                end_column = column + 3 * column_step

                # Skip this direction if the fourth space would be off the board.
                if end_row < 0:
                    continue
                if end_row >= ROWS:
                    continue
                if end_column < 0:
                    continue
                if end_column >= COLUMNS:
                    continue

                bits = ""
                has_four_bits = True

                # Look at the starting space and the next three spaces.
                # Build the four-bit pattern while confirming every space is filled
                for offset in range(4):
                    check_row = row + offset * row_step
                    check_column = column + offset * column_step
                    cell = board[check_row][check_column]

                    if cell is None:
                        has_four_bits = False
                        break

                    bits = bits + str(cell[1])

                if has_four_bits:
                    # Either direction along the line counts as spelling the target.
                    # Reverse the target so a line can match from either end
                    reversed_bits = ""
                    for bit_number in range(3, -1, -1):
                        reversed_bits = reversed_bits + target_bits[bit_number]

                    if bits == target_bits:
                        return True
                    if bits == reversed_bits:
                        return True

    return False


def play_game():
    """Run cooperative binary Connect Four with random computer obstacles."""
    
    # Create a separate row list so each board position can change on its own
    board = []

    # create new rows and columns for how many row and columns are defined by constant
    for row in range(ROWS):
        new_row = []
        for column in range(COLUMNS):
            new_row.append(None)
        board.append(new_row)

    # A number from zero to fifteen fits in the four bits needed for a win
    target = random.randint(0, 15)
    target_bits = format(target, "04b")
    player = 1

    while True:
        # The computer always makes a random move before the next human turn.
        # Full columns are skipped so the random move always has room to land
        open_columns = []
        for column in range(COLUMNS):
            if board[0][column] is None:
                open_columns.append(column)

        if len(open_columns) == 0:
            show_board(board, player, target, target_bits, -1, -1)
            print("The board is full. It is a draw!")
            input("Press Enter to return to the game menu: ")
            return

        # The computer picks an open column and a random bit without a strategy
        computer_column = random.choice(open_columns)
        computer_bit = random.randint(0, 1)

        # Search from the bottom so the computer piece falls to the lowest space
        for row in range(ROWS - 1, -1, -1):
            if board[row][computer_column] is None:
                board[row][computer_column] = ("computer", computer_bit)
                break

        # Yellow bits count too, so the computer can complete the target by chance
        if has_binary_connect_four(board, target_bits):
            if accounts.current_account is not None:
                accounts.update_account(
                    accounts.current_account["username"],
                    add_win=True,
                )

            show_board(
                board,
                player,
                target,
                target_bits,
                computer_column,
                computer_bit,
            )

            print("The bits spell the target. Players 1 and 2 win together!")
            input("Press Enter to return to the game menu: ")
            return

        # The top row tells us whether every column has filled up
        board_is_full = True
        for column in range(COLUMNS):
            if board[0][column] is None:
                board_is_full = False

        if board_is_full:
            show_board(
                board,
                player,
                target,
                target_bits,
                computer_column,
                computer_bit,
            )
            print("The board is full. It is a draw!")
            input("Press Enter to return to the game menu: ")
            return

        show_board(
            board,
            player,
            target,
            target_bits,
            computer_column,
            computer_bit,
        )

        column = -1

        while column == -1:
            column_choice = input("Player " + str(player) + ", choose a column (1-7): ")
            column_choice = column_choice.strip()

            # Let players request help without losing the current turn
            if column_choice.lower() == "h":
                show_help()
                input("Press Enter to return to the game: ")
                show_board(
                    board,
                    player,
                    target,
                    target_bits,
                    computer_column,
                    computer_bit,
                )
                continue

            # check for key to quit
            if column_choice.lower() == "q":
                print("Thanks for playing Binary Connect Four!")
                return

            if column_choice.lower() == "quit":
                print("Thanks for playing Binary Connect Four!")
                return

            # Check the input before converting it to a column number
            if not column_choice.isdigit():
                print("Please enter a number from 1 to 7.")
                continue

            chosen_number = int(column_choice)

            # column range validation
            if chosen_number < 1:
                print("Please choose a column from 1 to 7")
                continue
            if chosen_number > COLUMNS:
                print("Please choose a column from 1 to 7")
                continue

            # convert to index position
            column = chosen_number - 1

            if board[0][column] is not None:
                print("That column is full. Choose another one.")
                column = -1

        bit = -1 # initial value

        while bit == -1:
            bit_choice = input("Choose a bit (0 or 1): ")
            bit_choice = bit_choice.strip()

            if bit_choice.lower() == "h":
                show_help()
                input("Press Enter to return to the game: ")
                show_board(
                    board,
                    player,
                    target,
                    target_bits,
                    computer_column,
                    computer_bit,
                )
                continue

            if bit_choice.lower() == "q":
                print("Thanks for playing Binary Connect Four!")
                return

            if bit_choice.lower() == "quit":
                print("Thanks for playing Binary Connect Four!")
                return

            # chack for input and set
            if bit_choice == "0":
                bit = 0
            elif bit_choice == "1":
                bit = 1
            else:
                print("Please enter 0 or 1.")

        # Search from the bottom so the player's bit follows gravity
        for row in range(ROWS - 1, -1, -1):
            if board[row][column] is None:
                board[row][column] = ("players", bit)
                break

        if has_binary_connect_four(board, target_bits):
            # Save the shared team win to the signed-in user's account
            if accounts.current_account is not None:
                accounts.update_account(
                    accounts.current_account["username"],
                    add_win=True,
                )

            show_board(board, player, target, target_bits, -1, -1)
            print(RED + BRIGHT + "Players 1 and 2 win together!" + RESET)
            print("Your four bits spell " + target_bits + ", the binary form of " + str(target) + ".")
            input("Press Enter to return to the game menu: ")
            return

        # Win checks
        board_is_full = True

        for column in range(COLUMNS):
            if board[0][column] is None:
                board_is_full = False

        if board_is_full:
            show_board(board, player, target, target_bits, -1, -1)
            print("The board is full. It is a draw!")
            input("Press Enter to return to the game menu: ")
            return

        if player == 1:
            player = 2
        else:
            player = 1


if __name__ == "__main__":
    play_game() # run play_game method when main is called
