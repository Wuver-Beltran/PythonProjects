import time
import string
import random

class Colors:
    RESET   = '\033[0m'
    BOLD    = '\033[1m'
    UNDER   = '\033[4m'

    BLACK   = '\033[30m'
    RED     = '\033[31m'
    GREEN   = '\033[32m'
    YELLOW  = '\033[33m'
    BLUE    = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN    = '\033[36m'
    WHITE   = '\033[37m'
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

def Type(text, delay=0.01):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
print()

class Character:
    def __init__(Self, Name, Health, Attack, Exp, Level):
        Self.Name = Name
        Self.Health = Health
        Self.MaxHealth = Health
        Self.Attack = Attack
        Self.Exp = Exp
        Self.Level = Level

    def Alive(Self):
        return Self.Health > 0
    
    def Hit(Self, Damage):
        Self.Health = max(Self.Health - Damage, 0)

    def Heal(Self, Amount=None):
        if Amount is None:
            Healing = random.randint(1, 15)
        else:
            Healing = Amount

        Self.Health = min(Self.Health + Healing, Self.MaxHealth)
        return Healing


def MaxExp(level=1):
    return int(10 * (level ** 1.5))

def battle_loop(Playuh, Enemy):
    Moves = [f'{Colors.YL}Slash{Colors.RESET}']
    Attacking = [
        "You attacked with",
        "A strong hit using",
        "You swing your"
                ]

class Player(Character):
    def __init__(Self, Name):
        super().__init__(Name, Attack=10, Health=125, Exp=0, Level = 1)

class EasyEnemy(Character):
    def __init__(Self, Name):
        Attack = random.randint(5, 10)
        Health = random.randint(25, 75)
        Exp = random.randint(5, 10)
        super().__init__(Name, Health, Attack, Exp, Level=1)
    
class MediumEnemy(Character):
    def __init__(Self, Name):
        Attack = random.randint(15, 30)
        Health = random.randint(100, 200)
        Exp = random.randint(15, 20)
        super().__init__(Name, Health, Attack, Exp)
    
class HardEnemy(Character):
    def __init__(Self, Name):
        Attack = random.randint(45, 60)
        Health = random.randint(220, 450)
        Exp = random.randint(30, 60)
        super().__init__(Name, Health, Attack, Exp)

class EasyBoss(Character):
    def __init__(Self, Name):
        Attack = random.randint(15, 25)
        Health = random.randint(100, 150)
        Exp = random.randint(25, 50)
        super().__init__(Name, Health, Attack, Exp)

class MediumBoss(Character):
    def __init__(Self, Name):
        Attack = random.randint(30, 60)
        Health = random.randint(250, 500)
        Exp = random.randint(50, 100)
        super().__init__(Name, Health, Attack, Exp)

class HardBoss(Character):
    def __init__(Self, Name):
        Attack = random.randint(50, 80)
        Health = random.randint(550, 800)
        Exp = random.randint(100, 200)
        super().__init__(Name, Health, Attack, Exp)

def EasyBattle(Playuh, Enemy):
    Moves = []
    Moves.append(f'{Colors.YL}Slash{Colors.RESET}')
    Floors = random.sample(EEName, k=10)

    for F, Floor in enumerate(Floors):
        Enemy = EasyEnemy(Floor)
        CurrentFloor = f'Entering floor {Colors.BOLD}{F + 1}{Colors.RESET}...\n'
        Type(CurrentFloor)
        Greeting = random.choice([f'The enemy {Enemy.Name} ambushed you!', f'A wild {Enemy.Name} appeared!'])
        Type(f'{Greeting}\n')

        Attacking = [
            "You attacked with",
            "A strong hit using",
            "You swing your"
        ]

        while Playuh.Alive() and Enemy.Alive():
            Type(f'\nYour {Colors.GREEN}HP{Colors.RESET}: {Playuh.Health}/{Playuh.MaxHealth}, ATK: {Colors.GREEN}{Playuh.Attack}{Colors.RESET} | {Enemy.Name} {Colors.MAGENTA}HP{Colors.RESET}: {Enemy.Health}/{Enemy.MaxHealth}, ATK: {Colors.MAGENTA}{Enemy.Attack}{Colors.RESET}\n')

            if not Moves:
                print(f'You have {Colors.MAGENTA}NO{Colors.RESET} moves! Visit the {Colors.UNDER}Shop{Colors.RESET} to get some!')

            print(f'{Colors.BLUE}{Colors.UNDER}Moveset{Colors.RESET}')
            for M, Move in enumerate(Moves):
                MS = string.ascii_uppercase[M]
                Type(f'{MS}. {Move}\n')

            Action = input(f'Choose Action (Letter "HL" to {Colors.GREEN}Heal{Colors.RESET}): ').upper().strip()

            if Action in string.ascii_uppercase[:len(Moves)]:
                Index = string.ascii_uppercase.index(Action)
                Chosen = Moves[Index]
                Message = random.choice(Attacking)
                RanNum = random.randint(-5, 5)
                Enemy.Hit(Playuh.Attack + RanNum)

                if (Playuh.Attack + RanNum) > Playuh.Attack:
                    Type(f'{Message} {Chosen} and land a {Colors.BOLD}{Colors.BL}critical hit{Colors.RESET} dealing {Colors.RED}{Playuh.Attack + RanNum}{Colors.RESET}!')
                else:
                    Type(f'{Message} {Chosen} and land a blow dealing a {Colors.RED}{Playuh.Attack + RanNum}{Colors.RESET}!')

            elif Action == 'HL':
                HAm = Playuh.Heal()
                Type(f'You healed {Colors.GREEN}{HAm}{Colors.RESET}! Your HP is now {Colors.GREEN}{Playuh.Health}{Colors.RESET}/{Playuh.MaxHealth}')

            else:
                Type(f'{Colors.RD}Invalid move{Colors.RESET}: Turn missed!\n')

            if Enemy.Alive():
                if Enemy.Attack < 5:
                    RanNums = random.randint(-2, 2)
                    Playuh.Hit(Enemy.Attack + RanNums)
                    if (Enemy.Attack + RanNums) > Enemy.Attack:
                        Type(f'\n{Enemy.Name} did a {Colors.BOLD}{Colors.BL}critical{Colors.RESET} hit and dealt a {Colors.RED}{Enemy.Attack + RanNums}{Colors.RESET} to you!\n')
                    else:
                        Type(f'\n{Enemy.Name} dealt {Colors.RED}{Enemy.Attack + RanNums}{Colors.RESET} to you!\n')
                else:
                    RanNum = random.randint(-5, 5)
                    Damages = Enemy.Attack - RanNum
                    Playuh.Hit(Damages)

                    if Damages > Enemy.Attack:
                        Type(f'\n{Enemy.Name} did a {Colors.BOLD}{Colors.BL}critical{Colors.RESET} hit and dealt a {Colors.RED}{Damages}{Colors.RESET} to you!\n')
                    else:
                        Type(f'\n{Enemy.Name} dealt {Colors.RED}{Damages}{Colors.RESET} to you!\n')

        if Playuh.Alive():
            Type(f'\nYou {Colors.CYAN}DEFEATED{Colors.RESET} {Colors.RED}{Colors.BOLD}{Enemy.Name}{Colors.RESET}\n')
            Type(f'Gained 5 {Colors.YL}EXP{Colors.RESET}!\n')
            Playuh.Exp += 5
            Type(f'Current EXP: {Playuh.Exp}/{MaxExp()}\n\n')

            if Playuh.Exp >= MaxExp(Playuh.Level):
                Playuh.Exp -= MaxExp(Playuh.Level)
                Playuh.Level += 1
                Type(f'{Colors.GREEN}{Colors.BOLD}Level Up! Stats increased!{Colors.RESET}\n\n')
                Playuh.Attack += random.choices([0, 1, 2, 3, 4], weights=[5, 10, 3, 2, 1], k=1)[0]
                Playuh.MaxHealth += random.choices([0, 5, 10, 15, 20], weights=[5, 10, 3, 2, 1], k=1)[0]

        else:
            Type(f'\n{Colors.RED}{Colors.BOLD}You were defeated...\n{Colors.RESET}\n')
            break

        if F == 9 and Playuh.Alive():
                Boss = EasyBoss(f'{Colors.BOLD}{Colors.BR}Gladiator{Colors.RESET}')
                Type('The final floor has been opened.\n')
                Type(f'The boss {Colors.MAGENTA}{Boss.Name}{Colors.RESET} has been summoned.\n')

                RanNum = random.randint(-5, 5)
                Damage = Boss.Attack + RanNum
                Playuh.Hit(Damage)
                if Damage > Boss.Attack:
                    Type(f'\n{Boss.Name} did a {Colors.BOLD}{Colors.BL}critical{Colors.RESET} hit and dealt a {Colors.RED}{Damage}{Colors.RESET} to you!\n')
                else:
                    Type(f'\n{Boss.Name} dealt {Colors.RED}{Damage}{Colors.RESET} to you!\n')
                if Playuh.Alive():
                    Type(f'\nYou {Colors.CYAN}DEFEATED{Colors.RESET} the boss {Colors.RED}{Colors.BOLD}{Boss.Name}{Colors.RESET}!\n')
                    Type(f'Gained 20 {Colors.YL}EXP{Colors.RESET}!\n')
                    Playuh.Exp += 20
                    Type(f'Current EXP: {Playuh.Exp}/{MaxExp(Playuh.Level)}\n\n')
                    if Playuh.Exp >= MaxExp(Playuh.Level):
                        Playuh.Exp -= MaxExp(Playuh.Level)
                        Playuh.Level += 1
                        Type(f'{Colors.GREEN}{Colors.BOLD}Level Up! Stats increased!{Colors.RESET}\n')
                        Playuh.Attack += random.choices([0,1,2,3,4], weights=[5,10,3,2,1])[0]
                        Playuh.MaxHealth += random.choices([0,5,10,15,20], weights=[5,10,3,2,1])[0]
                else:
                    Type(f'\n{Colors.RED}{Colors.BOLD}You were defeated by the boss...\n{Colors.RESET}\n')
                    break

def Main():
    global EEName
    Playing = True
    Menus = ['Start Game', 'Shop', 'Player Stats', 'Settings', 'Exit']
    Slur = ['Nigga', 'Nigger', 'Negro']

    while Playing:
        Name = str(input(f'\nWhat you should be {Colors.BOLD}known{Colors.RESET} as: ')).capitalize()
        Playuh = Player(Name)

        if len(Name) < 1:
            Type(f'{Colors.RED}Error{Colors.RESET}: Name too short!\n\n')
            continue          
             
        if Name in Slur:
            Type(f'{Colors.MAGENTA}Error!{Colors.RESET} {Colors.BOLD}RACIST DETECTED!{Colors.RESET}\n')
            continue

        Type(f'{Colors.RED}May your battles be conquered{Colors.RESET} {Colors.BOLD}{Name}{Colors.RESET}.\n')

        while Playing:
            print(f'\n{Colors.BOLD}{Colors.UNDER}TRUE RAID{Colors.RESET}')
            for M, Menu in enumerate(Menus):
                MS = string.ascii_uppercase[M]
                Type(f'{Colors.BLUE}{MS}{Colors.RESET}. {Menu}\n')
            
            Raid = input(f'\nChoose to {Colors.CY}PLAY{Colors.RESET}: ').upper().strip()
            
            if Raid == 'A' or Raid == 'START GAME' or Raid == 'START' or Raid == 'GAME':
                Dungeon = input(f'Choose Dungeon {Colors.TL}Difficulty{Colors.RESET} ({Colors.GN}EASY{Colors.RESET}/{Colors.YL}MEDIUM{Colors.RESET}/{Colors.MAGENTA}HARD{Colors.RESET}): ').upper().strip()

                if Dungeon == 'EASY':
                    EEName = [
                              f'{Colors.GN}Goblin{Colors.RESET}', 
                              f'{Colors.CY}Slime{Colors.RESET}', 
                              f'{Colors.BR}Weakened Warrior{Colors.RESET}', 
                              f'{Colors.GN}Goblin{Colors.RESET}', 
                              f'{Colors.CY}Slime{Colors.RESET}', 
                              f'{Colors.BR}Weakened Warrior{Colors.RESET}', 
                              f'{Colors.GN}Goblin{Colors.RESET}', 
                              f'{Colors.CY}Slime{Colors.RESET}', 
                              f'{Colors.BR}Weakened Warrior{Colors.RESET}', 
                              f'{Colors.GN}Goblin{Colors.RESET}'
                              ]
                    Type(f'\nEntering {Colors.GN}Easy{Colors.RESET} Dungeon!\n\n')

                    while Playuh.Alive():
                        Opponent = EasyEnemy(random.choice(EEName))
                        EasyBattle(Playuh, Opponent)

                elif Dungeon == 'MEDIUM':
                    pass

                elif Dungeon == 'HARD':
                    pass

                else:
                    Secret = [f'{Colors.TL}{Colors.BOLD}Secret{Colors.RESET} Difficulty {Colors.BOLD}ENTERED!{Colors.RESET}', 'Invalid Option!']
                    Secrets = random.choices(Secret, weights=[0.2, 0.8], k=1)[0]
                    ST = Type(f'{Colors.RED}{Colors.BOLD}Error{Colors.RESET}: {Secrets}\n')
                    
                    if 'Secret Difficulty ENTERED!' in Secrets:
                        pass

                    else:
                        continue
            
            elif Raid == 'B' or Raid == 'SHOP':
                pass

            elif Raid == 'C' or Raid == 'PLAYER STATS' or Raid == 'STATS':
                pass

            elif Raid == 'D' or Raid == 'SETTINGS':
                Type('Nonexistent')

            elif Raid == 'E' or Raid == 'EXIT':
                Type(f'{Colors.BOLD}Exiting program...{Colors.RESET}')
                Playing = False
                break

            else:
                Type(f'{Colors.RED}{Colors.BOLD}Error{Colors.RESET}: Invalid Option!\n')
                continue
Main()