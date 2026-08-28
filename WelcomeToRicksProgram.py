import getpass
import hashlib
import re
import sqlite3
import sys

def create_account(cursor):
    EMAIL_REGEX = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    valid_email = False

    print('--- Create Account ---')

    first_name = input('First Name: ').strip()
    last_name = input('Last Name: ').strip()

    while not valid_email:
        email = input('Email: ').strip()
        if re.fullmatch(EMAIL_REGEX, email):
            valid_email = True
        else:
            print('Please enter a valid email address')

    username = input('Username: ').strip()
    password = getpass.getpass("Password: ").strip()
    
    cursor.execute('INSERT INTO users (first_name, last_name, email, username, password) VALUES(?,?,?,?,?)',
                   (first_name, last_name, email, username, password))
    cursor.connection.commit()

def login(cursor):
    pass

def confirm_exit(cursor):
    exit_choice = input('Are you sure you want to exit? (y/n) ').lower()
    match exit_choice:
        case 'y':
            sys.exit()
        case 'n':
            menu(cursor)
        case _:
            print('Please choose either y or n to confirm')
            confirm_exit(cursor)

def menu(cursor):
    print('Options:')
    print('1. Login to existing account')
    print('2. Create new account')
    print('3. Exit')
    try:
        main_menu_choice = int(input("Choose an option: ").strip())
    except ValueError:
        print('Please enter a valid number from the above options')
        menu(cursor)

    match main_menu_choice:
        case 1:
            login(cursor)
        case 2:
            create_account(cursor)
        case 3:
            confirm_exit(cursor)
        case _:
            raise ValueError('Invalid option')
            menu(cursor)

def main():
    db = sqlite3.connect('users.db')
    cursor = db.cursor()
    cursor.execute(
        'CREATE TABLE IF NOT EXISTS users(' \
        'id INTEGER PRIMARY KEY,' \
        'first_name TEXT NOT NULL,' \
        'last_name TEXT NOT NULL,' \
        'email TEXT NOT NULL UNIQUE,' \
        'username TEXT NOT NULL UNIQUE,' \
        'password TEXT NOT NULL' \
        ');')
    
    print('## Welcome to the Program ##')

    menu(cursor)

if __name__ == "__main__":
    main()
