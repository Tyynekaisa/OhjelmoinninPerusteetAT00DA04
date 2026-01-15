########################################################
# Task: A8_T2
# Title: Calculator
# Developer: Kaisa Juhola
# Date: 2024-11-08
########################################################
import A8_T2Lib


def showOptions() -> None:
    print("Options:")
    print("1 - Add")
    print("2 - Subtract")
    print("3 - Multiply")
    print("4 - Divide")
    print("0 - Exit")
    return None


def askChoice() -> int:
    Choice = int(input("Your choice: "))
    return Choice


def askValue(PPrompt: str) -> float:
    Value = float(input(f"Insert {PPrompt} value: "))
    return Value


def main() -> None:
    # 1. Initialize
    print("Program starting.")
    # 2. Operate
    while (True):
        showOptions()
        Choice = askChoice()
        if Choice == 0:
            print("Exiting program.\n")
            break
        elif Choice == 1:
            Addend1 = askValue("first addend")
            Addend2 = askValue("second addend")
            Sum = A8_T2Lib.add(Addend1, Addend2)
            print(f"{Addend1} + {Addend2} = {Sum}\n")
        elif Choice == 2:
            Minuend = askValue("minuend")
            Subtrahend = askValue("subtrahend")
            Diff = A8_T2Lib.subtract(Minuend, Subtrahend)
            print(f"{Minuend} - {Subtrahend} = {Diff}\n")
        elif Choice == 3:
            Multiplicant = askValue("multiplicand")
            Multiplier = askValue("multiplier")
            Prod = A8_T2Lib.multiply(Multiplicant, Multiplier)
            print(f"{Multiplicant} * {Multiplier} = {Prod}\n")
        elif Choice == 4:
            Dividend = askValue("dividend")
            Divisor = askValue("divisor")
            Prod = A8_T2Lib.divide(Dividend, Divisor)
            print(f"{Dividend} / {Divisor} = {Prod}\n")
    # 3. Cleanup
    print("Program ending.")
    return None


main()
