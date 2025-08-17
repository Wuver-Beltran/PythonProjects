import random
import re
import json
import time
import os
from datetime import datetime as dt
import string

class Colors:
    RESET   = '\033[0m'
    BOLD    = '\033[1m'
    UNDER   = '\033[4m'

    RD      = '\033[91m'        # Red
    GN      = '\033[92m'        # Green
    YL      = '\033[93m'        # Yellow
    BL      = '\033[94m'        # Blue
    MG      = '\033[95m'        # Magenta
    CY      = '\033[96m'        # Cyan
    WT      = '\033[97m'        # White
    DG      = '\033[90m'        # Dark Gray
    OR      = '\033[38;5;208m'  # Orange
    PP      = '\033[38;5;129m'  # Purple
    AQ      = '\033[38;5;87m'   # Aqua
    BR      = '\033[38;5;94m'   # Brown
    PK      = '\033[38;5;205m'  # Pink
    TL      = '\033[38;5;30m'   # Teal
    BK      = '\033[30m'        # Black

# File storing
UserDirect = 'Users.json'

if not os.path.exists(UserDirect):
    with open(UserDirect, 'w') as f:
        json.dump({}, f)

os.makedirs(UserDirect, exist_ok=True)

# Regex Requirements
UserNamePattern = re.compile(r"^\w{3,20}$")
UsernamePattern = re.compile(r"^\w{3,15}@\w+\.(com)$")
PasswordPattern = re.compile(r"^(?=.*[A-Za-z])(?=.*\d).{6,}$")

# Typewriting
def Type(text, delay=0.01):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

# Register 
def Register(): 
    Type(f'\n{Colors.DG}{'Register':-^15}{Colors.RESET}\n')
    UserName = input('Username: ').strip()

    if not UserNamePattern.match(UserName):
        print(f'\n{Colors.RD}Invalid user{Colors.RESET}: Use 3-20 Letters, Numbers!\n')
        return None

    User = input('Email: ').strip()

    if not UsernamePattern.match(User): # Invalid
        print(f'\n{Colors.RD}Invalid email{Colors.RESET}: Use 3-15 Letters, Numbers with @ and ".com"!\n')
        return None
    
    Password = input('Password: ').strip()

    if not PasswordPattern.match(Password): # Invalid
        print('\nInvalid password. Must be 6+ Characters with letters and numbers!\n')
        return None
    
    UserFile = f"{UserDirect}/{User}.json" # File

    if os.path.exists(UserFile): # If existent
        print('⚠️ File already exists!\n')
        return None
    
    # Data format (User)
    Data = {
        'Username': UserName,
        'Password': Password, 
        'History': []
           }
    
    # Save Data
    with open(UserFile, 'w') as f:
        json.dump(Data, f, indent=4)

    print(f'\n{Colors.GN}{Colors.BOLD}Registered Succesfully{Colors.RESET}.')
    return Data

# Login Function
def Login():
    print('\n<--Login-->\n')
    User = input('Email: ').strip()

    if not UsernamePattern.match(User): # Check user format
        print('\nInvalid user format!\n')
        return None
    
    Password = input('Password: ').strip()

    if not PasswordPattern.match(Password):
        print('\nInvalid password format!\n')
        return None
    
    UserFile = f'{UserDirect}/{User}.json'

    if not os.path.exists(UserFile): # File does not exist!
        print('\nUser not found!\n')
        return None
    
    with open(UserFile, 'r') as f:
        Data = json.load(f)

    if Data['Password'] != Password: # Password mismatched!
        print('✖️ Incorrect password!\n')
        return None
    
    print(f'Welcome back, {User}')
    return Data

# Saving Data
def SaveUserData(UserData):
    path = f'{UserDirect}/{UserData["User"]}.json'
    with open(path, 'w') as f:
        json.dump(UserData, f, indent=4)

# Main Menu
def Main():
    Optionals = ['Register', 'Login', 'Exit']
    print(f'\n{Colors.BOLD}{Colors.TL}Wuthering Pulls!{Colors.RESET}\n')
    while True:
        for Opt, Optional in enumerate(Optionals):
            Opts = string.ascii_uppercase[Opt]
            Type(f'{Colors.BOLD}{Opts}{Colors.RESET}. {Optional}')

        Choice = input('\nChoose: ').upper().strip()

        if Choice == 'A':
            User = Register()
            if User:
                return User
        elif Choice == 'B':
            User = Login()
            if User:
                return User
        elif Choice == 'C':
            return None
        else:
            print('Invalid input!')

# Run program
if __name__ == '__main__':
    User = Main()
    if User:
        print("\n🔓 Logged in. Ready for gacha!")
        
    else:
        print('Exiting...')


    




