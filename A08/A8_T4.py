########################################################
# Task: A8_T4
# Title: Years, Months and Weekdays
# Developer: Kaisa Juhola
# Date: 2024-11-09
########################################################
import A8_T4Lib
from datetime import datetime


def showOptions() -> None:
    print("Options:")
    print("1 - Calculate amount of timestamps during year")
    print("2 - Calculate amount of timestamps during month")
    print("3 - Calculate amount of timestamps during weekday")
    print("0 - Exit")
    return None


def askChoice() -> int:
    Choice = int(input("Your choice: "))
    return Choice


def askValue(PPrompt: str) -> str:
    Value = input(f"Insert {PPrompt}: ")
    return Value


def printResult(PStamp: str, PValue: str, PResult: int) -> None:
    print(f"Amount of timestamps during {PStamp} '{PValue}' is {PResult}\n")
    return None


def main() -> None:
    # 1. Initialize
    print("Program starting.")
    TimeStamps: list[datetime] = []
    # 2. Operate
    FileName = input("Insert filename: ")
    A8_T4Lib.readTimestamps(FileName, TimeStamps)
    while (True):
        showOptions()
        Choice = askChoice()
        if Choice == 0:
            print("Exiting program.\n")
            break
        elif Choice == 1:
            Value = int(askValue("year"))
            Amount = A8_T4Lib.calculateYears(Value, TimeStamps)
            printResult("year", Value, Amount)
        elif Choice == 2:
            Value = askValue("month")
            Amount = A8_T4Lib.calculateMonths(Value, TimeStamps)
            printResult("month", Value, Amount)
        elif Choice == 3:
            Value = askValue("weekday")
            Amount = A8_T4Lib.calculateWeekdays(Value, TimeStamps)
            printResult("weekday", Value, Amount)
    # 3. Cleanup
    TimeStamps.clear()
    print("Program ending.")
    return None


main()
