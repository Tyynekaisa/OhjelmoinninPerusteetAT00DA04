"""
File: A5_T6.py
Author: Kaisa Juhola
Date: 2024-10-04
Description: Tally Counter
"""
def showOptions() -> None:
    print("Options:")
    print("1 - Show count")
    print("2 - Increase count")
    print("3 - Reset count")
    print("0 - Exit")
    return None

def askChoice() -> int:
    Feed = (input("Your choice: "))
    if Feed.isnumeric() == True:
        Choice = int(Feed)
    else:
        Choice = 5
    return Choice

def showCount(Count: int) -> None:
    CountStr = str(Count)
    print(f"Current count - {CountStr}")
    print()
    return None

def increaseCount(Count: int) -> int:
    Count += 1
    print("Count increased!")
    print()
    return Count

def resetCount() -> int:
    Count = 0
    print("Cleared count!")
    print()
    return Count

def main() -> None:
    # 1 - Init
    print("Program starting.")

    # 2 - Operate
    Count = 0

    while True:
        showOptions()
        Choice = askChoice()

        if Choice == 1:
            showCount(Count)
        elif Choice == 2:
            Count = increaseCount(Count)
        elif Choice == 3:
            Count = resetCount()
        elif Choice == 0:
            print("Exiting program.")
            print()
            break
        else:
            print("Unknown option!")
            print()

    # 3 - Clean
    print("Program ending.")
    return None

main()
