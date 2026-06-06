import os
import sys

def init_terminal():
    if sys.platform.startswith('win'):
        os.system('cls')
    else:
        os.system('clear')

def display_logo():
    logo = r"""
        _                                _               _                ____  
  ___  (_)   __ _   _ __ ___     __ _  | |__     ___   | |_    __   __ |___ \ 
 / __| | |  / _` | | '_ ` _ \   / _` | | '_ \   / _ \  | __|   \ \ / /   __) |
 \__ \ | | | (_| | | | | | | | | (_| | | |_) | | (_) | | |_     \ V /   / __/ 
 |___/ |_|  \__, | |_| |_| |_|  \__,_| |_.__/   \___/   \__|     \_/   |_____|
            |___/                                                             
"""
    print(logo)

def main():
    init_terminal()
    display_logo()
    
    try:
        with open("script.py", "r", encoding="utf-8") as f:
            code = f.read()
        exec(code, globals())
    except FileNotFoundError:
        print("[Error] script.py not found.")
        input()

if __name__ == "__main__":
    main()