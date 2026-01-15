"""
File: A5_T5.py
Author: Kaisa Juhola
Date: 2024-10-04
Description: Menu-driven program
"""
def insertWord() -> str:
    Word = input("Insert word: ")
    print()
    return Word

def showWord(Word) -> None:
    print(f"Current word - \"{Word}\"")
    print()
    return None

def showReverseWord(Word) -> None:
    RevWord = Word[::-1]
    print(f"Word reversed - \"{RevWord}\"")
    print()
    return None

def main() -> None:
    # 1 - Init
    print("Program starting.")

    # 2 - Operate
    Word = ""

    while True:
        print("Options:")
        print("1 - Insert word")
        print("2 - Show current word")
        print("3 - Show current word in reverse")
        print("0 - Exit")

        Choice = int(input("Your choice: "))

        if Choice == 1:
            Word = insertWord()
        elif Choice == 2:
            showWord(Word)
        elif Choice == 3:
            showReverseWord(Word)
        elif Choice == 0:
            print("Exiting program.")
            print()
            break
        else:
            print("Unknown option! try again.")
            print()

    # 3 - Clean
    print("Program ending.")
    return None

main()
