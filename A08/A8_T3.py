########################################################
# Task: A8_T3
# Title: CNumber files
# Developer: Kaisa Juhola
# Date: 2024-11-08
########################################################
import A8_T3Lib


def showOptions() -> None:
    print("Options:")
    print("1 - Read values")
    print("2 - Amount of values")
    print("3 - Calculate sum of values")
    print("4 - Calculate average of values")
    print("0 - Exit")
    return None


def askChoice() -> int:
    Choice = int(input("Your choice: "))
    return Choice


def main() -> None:
    # 1. Initialize
    Values: list[float] = []
    print("Program starting.")
    # 2. Operate
    while (True):
        showOptions()
        Choice = askChoice()
        if Choice == 0:
            print("Exiting program.\n")
            break
        elif Choice == 1:
            FileName = input("Insert filename: ")
            A8_T3Lib.readValues(FileName, Values)
            print()
        elif Choice == 2:
            Amount = len(Values)
            print("Amount of values", Amount)
            print()
        elif Choice == 3:
            Sum = A8_T3Lib.calculateSum(Values)
            print("Sum of values {:.1f}".format(Sum))
            print()
        elif Choice == 4:
            Average = A8_T3Lib.calculateAverage(Values)
            print("Average of values {:.1f}".format(Average))
            print()
    # 3. Cleanup
    Values.clear()
    print("Program ending.")
    return None


main()
