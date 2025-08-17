import string
import time
import random

print(f"\n\n{'AI BOT':-^10}".rjust(30))

def Type(text, delay=0.05):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)

print()

def Typings(text, delay =0.01):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)

print()

BOT = 'Melodia'

Greetings = ['Hello, how may I help you?', 'Welcome, I am the bot that cooks!', 'Yo, What\'s up g!']
Greeting = random.choice(Greetings)

Commands = ['Data Types', 'Functions', 'Projects made by creator']

NonUnderstandings = ['I\'m sorry, I don\'t understand.', 'That\'s not in my data base, Unfortunately.', 'That\'s impossible for me to comprehend.']
NonUnderstanding = random.choice(NonUnderstandings)

Greets = ['hey', 'hello', 'yo', 'wsp', 'what\'s up', 'yurr', 'morning', 'afternoon']

Greeteds = ['Hello, how may I be of help?', 'Mhm, get straight to the point.', 'SYBAU! I\'m not getting paid enough for this.']
Greeted = random.choice(Greeteds)

Datas = ['String', 'Integer', 'Float', 'Bool', 'List/Array', 'Dictionary', 'Set']

print(f'{BOT}: {Greeting} (Write \'HELP\' for the commands!)')

while True:    
    Writing1 = input('You: ').lower().strip()

    if Writing1 == 'help':
        Type(f'\n{BOT}: Here are the commands!\n')
        for C, Command in enumerate(Commands):
            CS = string.ascii_uppercase[C]
            Type(f'{CS}. {Command}\n')


        Writing2 = input('You (A/B/C): ').upper().strip()

        if Writing2 == 'A':
            Typings(f'\n{BOT}: Sure, here are the data types!\n')
            for D, Data in enumerate(Datas):
                DS = string.ascii_uppercase[D]
                Type(f'{DS}. {Data}\n')

            Writing3 = input('You (A-G): ').upper().strip()

            if Writing3 == 'A':
                Type(f'\n{BOT}: A String is a sequence of characters. For example, "Hello".\n')
            elif Writing3 == 'B':
                Type(f'\n{BOT}: An Integer is a whole number, like 5 or -2.\n')
            elif Writing3 == 'C':
                Type(f'\n{BOT}: A Float is a number with a decimal point, like 3.14.\n')
            elif Writing3 == 'D':
                Type(f'\n{BOT}: A Bool is a Boolean value, which is either True or False.\n')
            elif Writing3 == 'E':
                Type(f'\n{BOT}: A List/Array is an ordered collection, like [1, 2, 3].\n')
            elif Writing3 == 'F':
                Type(f'\n{BOT}: A Dictionary is a collection of key-value pairs, like {{"name": "John"}}.\n')
            elif Writing3 == 'G':
                Type(f'\n{BOT}: A Set is an unordered collection of unique items, like {"{1, 2, 3}"}.\n')


    elif any(Writing1 == Greet for Greet in Greets):
        Type(f'{BOT}: {Greeted}\n')

    else:
        Type(f'{BOT}: {NonUnderstanding}\n')
