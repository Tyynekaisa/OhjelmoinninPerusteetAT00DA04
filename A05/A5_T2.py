"""
File: A5_T2.py
Author: Kaisa Juhola
Date: 2024-10-04
Description: Pass argument
"""

def frameWord(PWord: str) -> None:
    DecorativeLine = "*" * (2 + len(PWord) + 2)
    print(DecorativeLine)
    print("*" + " " + PWord + " " + "*")
    print(DecorativeLine)
    return None

def main() -> None:
    print("Program starting.")
    Word = input("Insert word: ")
    print()
    frameWord(Word)
    print()
    print("Program ending.")
    return None

main()
