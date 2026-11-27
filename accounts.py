"""Create accounts and save player information in a text file"""

import os

ACCOUNT_FILE = os.path.join(os.path.dirname(__file__), "accounts.txt")
current_account = None


def load_accounts():
    """Read account records from the text file"""
    accounts = {}

    try:
        file = open(ACCOUNT_FILE, "r", encoding="utf-8")
    except FileNotFoundError:
        return accounts

    for line in file:
        fields = line.rstrip("\n").split(";")

        if len(fields) == 4:
            username = fields[0]
            password = fields[1]

            try:
                balance = int(fields[2])
                wins = int(fields[3])
            except ValueError:
                continue

            accounts[username] = {
                "password": password,
                "balance": balance,
                "wins": wins,
            }

    file.close()
    return accounts


def save_accounts(accounts):
    """Write all account records to the text file"""
    file = open(ACCOUNT_FILE, "w", encoding="utf-8")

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

    file.close()


def update_account(username, new_balance = None, add_win = False):
    """Update a user's balance and/or add a game win, then save the file."""
    accounts = load_accounts()

    if username not in accounts:
        return False

    account = accounts[username]

    if new_balance is not None:
        account["balance"] = new_balance

    if add_win:
        account["wins"] = account["wins"] + 1

    save_accounts(accounts)

    if current_account is not None:
        if current_account["username"] == username:
            current_account["balance"] = account["balance"]
            current_account["wins"] = account["wins"]

    return True


def create_account():
    """Ask for a new username and password, then save the new account"""
    global current_account

    accounts = load_accounts()
    username = input("Choose a username: ").strip()
    password = input("Choose a password: ").strip()

    if username == "" or password == "":
        print("Username and password cannot be empty")
        return False

    if ";" in username or ";" in password:
        print("Username and password cannot contain a semicolon")
        return False

    if username in accounts:
        print("That username already exists. Please log in instead")
        return False

    accounts[username] = {
        "password": password,
        "balance": 3,
        "wins": 0,
    }
    save_accounts(accounts)

    current_account = {
        "username": username,
        "password": password,
        "balance": 3,
        "wins": 0,
    }
    print("Account created. You have 3 credits")
    return True


def login():
    """Ask for an existing username and password"""
    global current_account

    accounts = load_accounts()
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    if username not in accounts:
        print("Account not found. Please create an account first")
        return False

    if accounts[username]["password"] != password:
        print("Incorrect password")
        return False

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
            print("Please choose 1, 2, or 0")

    return True
