# To-Do List

FILENAME = 'To-Do.txt'

import os

ToDoList = []

if os.path.exists(FILENAME):
    with open(FILENAME, 'r') as file:
        ToDoList = [line.strip() for line in file if line.strip()]

def SaveTasks():
    with open(FILENAME, 'w') as file:
        for Task in ToDoList:
            file.write(Task + '\n')

while True:
    print('\nTo-Do List:')
    if not ToDoList:
        print('Empty')

    else:
        for A, Task in enumerate(ToDoList, 1):
            print(f'{A}. {Task}')

    Options = ['Add Task', 'Remove Task', 'Mark Task', 'Unmark Task', 'Exit']

    print('\nOptions:')
    for B, Option in enumerate(Options, 1):
        print(f'{B}. {Option}')


    Choice1 = input('Choose an Option (1-5): ').strip()
    
    if Choice1 == '1':
        Task = input('Enter New Task: ').strip()
        if Task:
            Task = '[ ] ' + Task
            ToDoList.append(Task)
            SaveTasks()
            print(f"Task '{Task}' Added.")

    elif Choice1 == '2':
        try:
            if not ToDoList:
                print('\nNothing to remove.')

            else:
                RemoveIndex = int(input('Enter Task Number to remove: '))
                if 1 <= RemoveIndex <= len(ToDoList):
                    Removed = ToDoList.pop(RemoveIndex - 1)
                    SaveTasks()
                    print(f"Task '{Removed}' Removed")

                else:
                    print('Invalid Task Number')
                
        except ValueError:
            print('Please enter a valid number.')

    elif Choice1 == '3':
        if not ToDoList:
            print('\nNo task to mark as done.')

        else:
            try:
                DoneIndex = int(input('Enter task number to be marked: '))
                if 1 <= DoneIndex <= len(ToDoList):
                    Task = ToDoList[DoneIndex - 1]
                    if Task.startswith('[X]'):
                        print('Task already marked as done.')

                    else:
                        ToDoList[DoneIndex - 1] = "[X]" + Task[3:]
                        SaveTasks()
                        print(f'Task "{Task}" has been marked.')

                else:
                    print('Invalid number.')
            
            except Exception:
                print('Error Found! Choose accordingly!')
    
    elif Choice1 == '4':
        if not ToDoList:
            print('\nNo task to unmark.')

        else:
            try:
                UnDoneIndex = int(input('Enter task number to unmark: '))
                if 1 <= UnDoneIndex <= len(ToDoList):
                    Task = ToDoList[UnDoneIndex - 1]
                    if Task.startswith('[ ]'):
                        print('Task already unmarked.')

                    else:
                        ToDoList[UnDoneIndex - 1] = "[ ]" + Task[3:]
                        SaveTasks()
                        print(f'Task "{Task}" has been unmarked.')

                else:
                    print('Invalid number.')
            
            except Exception:
                print('Error Found! Choose accordingly!')


    elif Choice1 == '5':
        print(f'Exiting, goodbye.')
        break

    else:
        print(f'\nInvalid Option!')
        continue
        


