import os
def clear_terminal():
    system = os.name
    if system == 'nt':
        os.system('cls')
    elif system == 'unix':
        os.system('clear')