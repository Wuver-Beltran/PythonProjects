# Conversion Project
import time
import string

def Type(text, delay=0.01):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)

print()

class Color:
    BLUE = '\033[34m'
    RED = '\033[35m'
    YELLOW  = '\033[33m'

    RESET = '\033[0m'
    BOLD = '\033[1m'

Units = ['Milligram', 'Gram', 'Kilogram', 'Metric Ton', 'Ounce', 'Pound', 'Stone']
History = []

while True:     
        Historical = input(f'Press "{Color.BLUE}ENTER{Color.RESET}" to start or {Color.BOLD}History{Color.RESET}: ').lower().strip()

        if Historical == 'history':
            if not History:
                Type(f'{Color.RED}Error{Color.RESET}: You haven\'t converted anything yet.\n\n')

            else:
                Type(f'\n{Color.BLUE}Conversion{Color.RESET} History\n')
                for Record in History:
                    Type(Record + '\n')
                print()

                Clear = input(f'{Color.RED}Clear{Color.RESET} history (Y/N): ').upper().strip()

                if Clear == 'Y':
                    History.clear()
                    Type(f'History has been {Color.BLUE}{Color.BOLD}cleared{Color.RESET}.\n\n')
                
                elif Clear == 'N':
                    continue

                else:
                    Type(f'{Color.RED}{Color.BOLD}Error{Color.RESET}: I don\'t understand\n')
                    continue

        elif Historical:
          while True:
            print(f'Input {Color.BLUE}number{Color.RESET} to convert ({Color.YELLOW}KG{Color.RESET}): ', end='', flush=True)
            try:
                RawNum = float(input())

            except ValueError:
                 Type(f'{Color.RED}Error{Color.RESET}: Number expected.\n') 
                 continue
    
            Type(f'Choose which {Color.RED}{Color.BOLD}unit{Color.RESET} to convert to\n')   
        
            for U, Unit in enumerate(Units):
                US = string.ascii_uppercase[U]
                Type(f'{Color.BOLD}{US}{Color.RESET}. {Unit}\n')

            Choice = input(f'Choose {Color.BLUE}{Color.BOLD}letter{Color.RESET}: ').upper().strip()

            if Choice == 'A': # Milligram
                MG = RawNum * 1000000
                Type(f'Converted into {Color.BLUE}Milligram{Color.RESET}: {Color.BOLD}{MG:2f} MG{Color.RESET}\n\n')
                History.append(f'{RawNum} {Color.YELLOW}KG{Color.RESET} to {MG:2f} {Color.BLUE}MG{Color.RESET}')
                break

            elif Choice == 'B':  # Gram
                G = RawNum / 1000
                Type(f'Converted into {Color.BLUE}Gram{Color.RESET}: {Color.BOLD}{G:2f} G{Color.RESET}\n\n')
                History.append(f'{RawNum} {Color.YELLOW}KG{Color.RESET} to {G:2f} {Color.BLUE}G{Color.RESET}')
                break

            elif Choice == 'C':  # Kilogram
                KG = RawNum
                Type(f'Converted into {Color.BLUE}Kilogram{Color.RESET}: {Color.BOLD}{KG:2f} KG{Color.RESET}\n\n')
                History.append(f'{RawNum} {Color.YELLOW}KG{Color.RESET} to {KG:2f} {Color.BLUE}KG{Color.RESET}')
                break

            elif Choice == 'D':  # Metric Ton
                MT = RawNum / 1000
                Type(f'Converted into {Color.BLUE}Metric Ton{Color.RESET}: {Color.BOLD}{MT:2f} T{Color.RESET}\n\n')
                History.append(f'{RawNum} {Color.YELLOW}KG{Color.RESET} to {MT:2f} {Color.BLUE}T{Color.RESET}')
                break

            elif Choice == 'E':  # Ounce
                OZ = RawNum * 35.27396
                Type(f'Converted into {Color.BLUE}Ounce{Color.RESET}: {Color.BOLD}{OZ:2f} OZ{Color.RESET}\n\n')
                History.append(f'{RawNum} {Color.YELLOW}KG{Color.RESET} to {OZ:2f} {Color.BLUE}OZ{Color.RESET}')
                break

            elif Choice == 'F':  # Pound
                LB = RawNum * 2.20462
                Type(f'Converted into {Color.BLUE}Pound{Color.RESET}: {Color.BOLD}{LB:2f} LB{Color.RESET}\n\n')
                History.append(f'{RawNum} {Color.YELLOW}KG{Color.RESET} to {LB:2f} {Color.BLUE}LB{Color.RESET}')
                break

            elif Choice == 'G':  # Stone
                ST = RawNum * 0.157473
                Type(f'Converted into {Color.BLUE}Stone{Color.RESET}: {Color.BOLD}{ST:2f} ST{Color.RESET}\n\n')
                History.append(f'{RawNum} {Color.YELLOW}KG{Color.RESET} to {ST:2f} {Color.BLUE}ST{Color.RESET}')
                break
        

            else:
                Type(f'{Color.RED}{Color.BOLD}Error{Color.RESET}: None of the choices\n\n')
                continue
        
        else:
             Type(f'Unfortunately, I {Color.BOLD}cannot{Color.RESET} harken your request.\n\n')
             continue
