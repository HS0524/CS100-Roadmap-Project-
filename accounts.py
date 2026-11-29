"""Create accounts and save player information in a text file"""

import os # import for advanced filing

# defne the account txt file
ACCOUNT_FILE = os.path.join(os.path.dirname(__file__), "accounts.txt")
current_account = None

def load_accounts():
    """Read account records from the text file"""
    accounts = {}

    # Try opening the file in read mode with encoding
    try:
        file = open(ACCOUNT_FILE, "r", encoding="utf-8")
    except FileNotFoundError:
        return accounts

    # loop through file and delimiters
    for line in file:
        # Semicolons divide each saved account into four fields
        fields = line.rstrip("\n").split(";")

        # check for correct length then parse
        if len(fields) == 4:
            username = fields[0]
            password = fields[1]

            try:
                balance = int(fields[2])
                wins = int(fields[3])
            except ValueError:
                continue # Ignore a damaged record instead of stopping the whole login

            accounts[username] = {
                "password": password,
                "balance": balance,
                "wins": wins,
            }

    file.close() # close the file
    return accounts


def save_accounts(accounts):
    """Write all account records to the text file"""
    file = open(ACCOUNT_FILE, "w", encoding="utf-8")

    # for each account save to file in structured manner
    for username, account in accounts.items():
        line = (
            username
            + ";"
            + account["password"]
            + ";"
            + str(account["balance"])
            + ";"
            + str(account["wins"])
            + "\n"
        )
        file.write(line)

    file.close() # close the file


def update_account(username, new_balance = None, add_win = False):
    """Update a user's balance and/or add a game win, then save the file"""
    accounts = load_accounts()

    # Do not write changes if the username is not in the saved account list
    if username not in accounts:
        return False

    account = accounts[username] # save to local

    if new_balance is not None:
        account["balance"] = new_balance

    if add_win:
        account["wins"] = account["wins"] + 1

    # Save the changed record while keeping every other user's information
    save_accounts(accounts) # call save_accounts with local account to persist

    if current_account is not None:
        # Refresh the signed-in copy so the menu shows the new totals
        if current_account["username"] == username:
            current_account["balance"] = account["balance"]
            current_account["wins"] = account["wins"]

    return True


def create_account():
    """Ask for a new username and password, then save the new account"""
    global current_account

    accounts = load_accounts()

    # prompt for username and password and strip
    username = input("Choose a username: ").strip()
    password = input("Choose a password: ").strip()


    # input validation
    if username == "" or password == "":
        print("Username and password cannot be empty")
        return False

    if ";" in username or ";" in password:
        # A semicolon would be mistaken for a field separator in the file
        print("Username and password cannot contain a semicolon")
        return False

    if username in accounts:
        print("That username already exists. Please log in instead")
        return False

    # New accounts start with three credits and no wins
    accounts[username] = {
        "password": password,
        "balance": 3,
        "wins": 0,
    }
    save_accounts(accounts) # call save_accounts with local account to persist

    current_account = {
        "username": username,
        "password": password,
        "balance": 3,
        "wins": 0,
    }
    print("Account created. You have 3 credits") # success message
    
    return True


def login():
    """Ask for an existing username and password"""
    global current_account

    accounts = load_accounts()
    
    # prompt for username and password and strip
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    # input validation
    if username not in accounts:
        print("Account not found. Please create an account first")
        return False

    # Compare the entered password with the saved password for this account
    if accounts[username]["password"] != password:
        print("Incorrect password")
        return False

    # define account dictionary
    current_account = {
        "username": username,
        "password": accounts[username]["password"],
        "balance": accounts[username]["balance"],
        "wins": accounts[username]["wins"],
    }
    print("Welcome back, " + username + "!")

    return True


def account_access():
    """Require create an account or log in before continuine"""

    # while there is a user, prompt for login or create account
    while current_account is None:
        print("\n1: Log in")
        print("2: Create account")
        print("0: Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            login()
        elif choice == "2":
            create_account()
        elif choice == "0":
            return False
        else:
            print("Please choose 1, 2, or 0") # invalid

    return True
