import random  # used for random computer input

def create_board():
    """Initializes a 4x4 grid with empty cells and spawns two starting tiles."""
    board = [[{"value": 0, "type": "empty"} for _ in range(4)] for _ in range(4)]
    spawn_tile(board)
    spawn_tile(board)
    return board

def spawn_tile(board):
    """Finds empty cells and spawns a random int, float, or str tile."""
    empty_cells = []
    for r in range(4):
        for c in range(4):
            if board[r][c]["type"] == "empty":
                empty_cells.append((r, c))
    
    if not empty_cells:
        return
    
    r, c = random.choice(empty_cells)
    tile_type = random.choice(["int", "float", "str"])
    
    # Authentic 2048 probability: 80% chance for 2, 20% chance for 4
    base_val = random.choice([2, 2, 2, 4])
    
    if tile_type == "int":
        board[r][c] = {"value": base_val, "type": "int"}
    elif tile_type == "float":
        board[r][c] = {"value": float(base_val), "type": "float"}
    else:
        board[r][c] = {"value": str(base_val), "type": "str"}

def print_board(board, score=0):
    """Renders the board with dash lines and Python syntax representation."""
    print(f"\n\033[96mTYPECASTING 2048  |  Score: {score}\033[0m")
    print("\033[96m---------------------------------\033[0m")
    
    for row in board:
        row_str = "\033[96m|\033[0m"
        for cell in row:
            if cell["type"] == "empty":
                row_str += "       \033[96m|\033[0m"
            else:
                val = cell["value"]
                t = cell["type"]
                
                # Format syntax: strings get quotes, floats get decimals, ints stay plain
                if t == "str":
                    display_val = f"'{val}'"
                elif t == "float":
                    display_val = f"{val:.1f}"
                else:
                    display_val = str(val)
                    
                row_str += f" \033[1m{display_val:^5}\033[0m \033[96m|\033[0m"
        print(row_str)
        print("\033[96m---------------------------------\033[0m")
    print()

def process_row_left(row, score_ref):
    """Processes a row left, handling successful merges and throwing TypeErrors on type clashes."""
    non_empty = [tile for tile in row if tile["type"] != "empty"]
    new_row = []
    
    i = 0
    while i < len(non_empty):
        current_tile = non_empty[i]
        
        if i + 1 < len(non_empty):
            next_tile = non_empty[i + 1]
            
            # Convert values to float for accurate numerical comparison
            try:
                curr_num = float(current_tile["value"])
                next_num = float(next_tile["value"])
            except ValueError:
                curr_num, next_num = None, None
            
            # CASE 1: Numerical values match, but types DO NOT match -> TYPE ERROR TRAP!
            if curr_num == next_num and current_tile["type"] != next_tile["type"]:
                print(f"\n\033[91mTraceback (most recent call last):")
                print(f"  File '2048.py', line 75, in process_row_left")
                print(f"    TypeError: unsupported operand type(s) for +: '{current_tile['type']}' and '{next_tile['type']}'\033[0m")
                print(f"\033[93m  [!] Crash averted: Tried to merge {current_tile['value']} ({current_tile['type']}) with {next_tile['value']} ({next_tile['type']}). Tiles remain separate!\033[0m\n")
                
                new_row.append(current_tile)
                i += 1  # Blocked from merging, moves past
                
            # CASE 2: Both numerical values AND types match -> SUCCESSFUL MERGE!
            elif curr_num == next_num and current_tile["type"] == next_tile["type"]:
                if current_tile["type"] == "int":
                    merged_val = current_tile["value"] * 2
                    new_row.append({"value": merged_val, "type": "int"})
                    score_ref[0] += merged_val
                elif current_tile["type"] == "float":
                    merged_val = round(current_tile["value"] * 2, 1)
                    new_row.append({"value": merged_val, "type": "float"})
                    score_ref[0] += int(merged_val)
                elif current_tile["type"] == "str":
                    doubled_num = int(float(current_tile["value"])) * 2
                    merged_val = str(doubled_num)
                    new_row.append({"value": merged_val, "type": "str"})
                    score_ref[0] += doubled_num
                i += 2  # Consumed both tiles
                
            # CASE 3: Numerical values don't match at all -> Slide past peacefully
            else:
                new_row.append(current_tile)
                i += 1
        else:
            new_row.append(current_tile)
            i += 1
            
    # Pad remainder of row with empty cells
    while len(new_row) < 4:
        new_row.append({"value": 0, "type": "empty"})
        
    return new_row

def transpose(board):
    """Transposes rows and columns to handle vertical movements horizontally."""
    return [[board[r][c] for r in range(4)] for c in range(4)]

def reverse_row(row):
    """Reverses a row for right/down movements."""
    return row[::-1]

def process_move(board, direction, score_ref):
    """Handles board transformation based on W, A, S, D directions."""
    original_board = [row[:] for row in board]
    
    if direction == 'A':  # Left
        board = [process_row_left(row, score_ref) for row in board]
    elif direction == 'D':  # Right
        board = [reverse_row(process_row_left(reverse_row(row), score_ref)) for row in board]
    elif direction == 'W':  # Up
        board = transpose(board)
        board = [process_row_left(row, score_ref) for row in board]
        board = transpose(board)
    elif direction == 'S':  # Down
        board = transpose(board)
        board = [reverse_row(process_row_left(reverse_row(row), score_ref)) for row in board]
        board = transpose(board)
        
    changed = (board != original_board)
    return changed, board

def has_valid_neighbor(tile1, tile2):
    """Returns True if two adjacent tiles have matching numerical values and matching types."""
    try:
        val1 = float(tile1["value"])
        val2 = float(tile2["value"])
    except ValueError:
        return False
        
    values_match = (val1 == val2)
    types_match = (tile1["type"] == tile2["type"])
    return values_match and types_match

def check_game_over(board):
    """Checks if the board is full and no valid type/value matches remain."""
    for r in range(4):
        for c in range(4):
            if board[r][c]["type"] == "empty":
                return False
            # Check right neighbor
            if c + 1 < 4 and has_valid_neighbor(board[r][c], board[r][c+1]):
                return False
            # Check down neighbor
            if r + 1 < 4 and has_valid_neighbor(board[r][c], board[r+1][c]):
                return False
    return True

def play_game():
    """Main game loop for Typecasting 2048."""
    board = create_board()
    score_ref = [0]
    game_over = False
    
    print("\n\033[92m=== Typecasting 2048 Initialized Successfully ===\033[0m")
    
    while not game_over:
        print_board(board, score_ref[0])
        choice = input("Move (\033[93mW\033[0m: Up, \033[93mA\033[0m: Left, \033[93mS\033[0m: Down, \033[93mD\033[0m: Right, \033[91mQ\033[0m: Quit): ").strip().upper()
        
        if choice == 'Q':
            print("\nExiting arcade session...")
            break
            
        if choice not in ['W', 'A', 'S', 'D']:
            print("\033[91m[!] Invalid input! Please use W, A, S, or D.\033[0m")
            continue
            
        changed, board = process_move(board, choice, score_ref)
        
        if changed:
            spawn_tile(board)
        else:
            print("\033[93m[!] Move blocked: No tiles could slide or merge in that direction.\033[0m")
            
        if check_game_over(board):
            print_board(board, score_ref[0])
            print("\n\033[91mGAME OVER! Your script crashed with too many unhandled type errors.\033[0m")
            game_over = True
            
    print(f"Final Score: {score_ref[0]}")
    return score_ref[0]

if __name__ == "__main__":
    play_game()