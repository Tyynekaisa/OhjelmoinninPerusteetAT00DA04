"""
File: A5_T3.py
Author: Kaisa Juhola
Date: 2024-10-04
Description: Ask name
"""

def askName() -> str:
    Name = input("Insert name: ")
    return Name

def greetUser(PName: str) -> None:
    print(f"Hello {PName}!")
    return None

def main() -> None:
    # 1 - Init
    print("Program starting.")
    # 2 - Operate
    Name = askName()
    greetUser(Name)
    # 3 - Clean
    print("Program ending.")
    return None

main()
