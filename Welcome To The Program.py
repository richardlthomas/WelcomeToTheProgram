# Import Library
import getpass
import bcrypt
import os
import json

USERS_FILE = "users.json"


def load_users():
    if not os.path.exists(USERS_FILE):
        return []

    with open(USERS_FILE, "r", encoding="utf-8") as file:
        return json.load(file).get("users", [])


def save_users(users):
    with open(USERS_FILE, "w", encoding="utf-8") as file:
        json.dump({"users": users}, file, indent=2)


def create_account():
    print("\n--- Create Account ---")

    first_name = input("First Name: ")
    last_name = input("Last Name: ")

    print(f"Hello, {first_name} {last_name}. Please proceed with creating your user account.")

    while True:
        email = input("E-Mail: ").strip()

        if "@" in email:
            break

        print(f"I'm sorry, {first_name}. That is not a valid email address.")

    users = load_users()

    while True:
        username = input("Create a username: ").strip()

        if any(user["username"] == username for user in users):
            print("That username already exists.")
        else:
            break

    password = getpass.getpass("Create a password: ")

    users.append(
        {
            "username": username,
            "email": email,
            "password": bcrypt.hashpw(
                password.encode(),
                bcrypt.gensalt()
            ).decode(),
        }
    )

    save_users(users)

    print(f"Account setup complete. Please proceed, {username}.")


def login():
    while True:
        print("\n--- Login ---")

        username = input("Username: ").strip()

        attempts = 0

        while attempts < 3:

            password = getpass.getpass("Password: ")

            for user in load_users():

                if (
                    user["username"] == username
                    and bcrypt.checkpw(
                        password.encode(),
                        user["password"].encode(),
                    )
                ):
                    print(f"Login successful! Welcome to The Program {username}")
                    return

            attempts += 1

            print(
                f"Invalid username or password. "
                f"Attempts remaining: {3 - attempts}"
            )

        choice = input(
            "\n3 failed attempts.\n"
            "1. Create Account\n"
            "2. Try Again\n"
            "Choice: "
        ).strip()

        if choice == "1":
            create_account()
        elif choice == "2":
            continue
        else:
            print("Invalid selection.")


print("## Welcome to The Program ##")

if not os.path.exists(USERS_FILE):
    create_account()

login()