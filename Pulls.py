import time
import random
import json
import re
import os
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
BaseFolder = 'DataFiles'
UserFolder = os.path.join(BaseFolder, 'UserData')
UserFile = os.path.join(BaseFolder, 'Users.json')

os.makedirs(UserFolder, exist_ok=True)
if not os.path.exists(UserFile):
    with open(UserFile, 'w') as f:
        json.dump({}, f)

# REGEX Requirement
NamePattern = re.compile(r'^\w{3,20}$')
EmailPattern = re.compile(r'^\w{3,15}@\w+\.(com)$')
PasswordPattern = re.compile(r'^(?=.*[A-Za-z])(?=.*\d).{6,}$')

# Typewriting Effect
def Type(text, delay=0.01):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

# Save Users
def SaveUsers(Users):
    with open(UserFile, 'w') as f:
        json.dump(Users, f, indent=2)

def LoadUsers():
    with open(UserFile, 'r') as f:
        return json.load(f)
    

# Register Users
def Register():
    Type(f'\n{'Register':-^15}\n')
    Name = input('Create Username: ').strip()

    if not NamePattern.match(Name):
        Type(f'{Colors.RD}Invalid Error{Colors.RESET}: Name must be at least 3 letters and maximum of 20!\n')
        return None
        
    Email = input('Create Email: ').strip()

    if not EmailPattern.match(Email):
        Type(f'{Colors.RD}Invalid Error{Colors.RESET}: Email must be 3-15 letters long ending in ".com"!\n')
        return None
    
    Password = input('Create Password: ')

    if not PasswordPattern.match(Password):
        Type(f'{Colors.RD}Invalid Error{Colors.RESET}: Password must be at least 6 letters and include a number!\n')
        return None
    
    Users = LoadUsers()
    if Email in Users:
        Type(f'{Colors.RD}Existing Error{Colors.RESET}: Email already registered!\n')
        return None
    
    Users[Email] = {
            "Username": Name,
            "Password": Password,
            "History": []
                   }

    SaveUsers(Users)

    # Folder for user-specific files
    USERFolder = os.path.join(UserFolder, Email.replace('@', '_at_'))
    os.makedirs(USERFolder, exist_ok=True)
    
    Type(f'{Colors.GN}Registered Succesfully!{Colors.RESET}\n')
    return Users[Email], Email

# Login
def Login():
    Type(f'\n{'Login':-^15}')

    Email = input('Email: ').strip()
    if not EmailPattern.match(Email):
        Type(f'{Colors.RD}Invalid Error{Colors.RESET}: Email format incorrect!\n')
        return None

    Password = input('Password: ').strip()
    if not PasswordPattern.match(Password):
        Type(f'{Colors.RD}Invalid Error{Colors.RESET}: Password format incorrect!\n')
        return None
    
    Users = LoadUsers()
    if Email not in Users:
        Type(f'{Colors.RD}Invalid Error{Colors.RESET}: Email not registered!\n')

    if Users[Email]['Password'] != Password:
        Type(f'{Colors.RD}Invalid Error{Colors.RESET}: Incorrect Password!\n')
        return None
    
    Type(f'\nWelcome back, {Colors.BOLD}{Users[Email]['Username']}!{Colors.RESET}\n')
    return Users[Email], Email

# Main Menu
def Main():
    Options = ['Register', 'Login', 'Exit']
    while True:
        Type(f'\n{Colors.BOLD}{Colors.TL}Wuthering Pulls!{Colors.RESET}\n')

        for Opt, Option in enumerate(Options):
            Opts = string.ascii_uppercase[Opt]
            Type(f'{Colors.BOLD}{Opts}{Colors.RESET}. {Option}')

        Choice = input('\nChoose: ').upper().strip()
        if Choice == 'A':
            User, Email = Register()
            if User:
                return User, Email
        elif Choice == 'B':
            User, Email = Login()
            if User:
                return User, Email
        elif Choice =='C':
            return None, None
        else:
            Type(f'{Colors.RD}Invalid input!{Colors.RESET}\n') 

def GachaPull(User, Email, Pity):
    Characters = {
                '5-Star': ['Yinlin', 'Carlotta', 'Chisa', 'Jiyan', 'Phoebe'],
                "4-Star": ["Yangyang", "Aalto", "Danjin", "Yuanwu", "Chixia"],
                "3-Star": ["Rectifier", "Broadblade Sword", "Sword", "Gun"]
                     }
        
    Rates = {
            '5-Star': 0.01, # 1%
            '4-Star': 0.09, # 9%
            '3-Star': 0.90 # 90%
                }


    Type(f"\n{Colors.BOLD}{Colors.CY}Pulling...{Colors.RESET}\n")
    time.sleep(1)
    if Pity == 10:
        Rarity = '5-Star'
        Color = Colors.OR
        Pity = 0

    else:
        Roll = random.random()
        if Roll <= Rates['5-Star']:
            Rarity = '5-Star'
            Color = Colors.OR
            Pity = 0
        elif Roll <= Rates['4-Star']:
            Rarity = '4-Star'
            Color = Colors.MG
            Pity += 1
        else:
            Rarity = '3-Star'
            Color = Colors.WT
            Pity += 1

    Pulled = random.choice(Characters[Rarity])
    Type(f'{Color}{Rarity} Acquired: {Pulled}{Colors.RESET}')
    
    Users = LoadUsers()
    Users[Email] = User
    if Email in Users:
        User['History'].append({'Rarity': Rarity, 'Character': Pulled})
        SaveUsers(Users) 
    else:
        Type(f'{Colors.RD}Save Failed:{Colors.RESET} Email not found in records.')

    return Pity   

if __name__ == '__main__':
    User, Email = Main()
    Pity = 0
    if User:
        Type(f'\n{Colors.BOLD}{Colors.GN}Logged in{Colors.RESET}. Ready for Gacha!\n')
        
        while True:
            Choice = input(f'{Colors.BOLD}Do you want to pull? (Y/N): {Colors.RESET}').upper().strip()
            if Choice == 'Y':
                Pity = GachaPull(User, Email, Pity)

            elif Choice == 'N':
                Type('Returning to main menu...')
                break
            else:
                Type(f'{Colors.RD}Invalid input!{Colors.RESET}')
                continue

    else:
        Type('Exiting!!!')
        
    



