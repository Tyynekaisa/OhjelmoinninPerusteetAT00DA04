"""
File: A7_T2.py
Author: Kaisa Juhola
Date: 2024-11-05
Description: Analyse separated values
"""


# Functions
def collectList(PIntList: list[int]) -> None:
    String = input("Insert comma separated integers: ")
    StringList = String.split(",")
    PIntList.clear()
    for element in StringList:
        if element.isnumeric():
            Integer = int(element)
            PIntList.append(Integer)
        else:
            print(f"Invalid value '{element}' detected.")
    return None


def calculateSum(PIntList: list[int]) -> None:
    Sum = 0
    if len(PIntList) == 0:
        print("No values to analyse.")
    else:
        print(f"There are {len(PIntList)} integers in the list.")
        for element in PIntList:
            Sum += element
            if Sum % 2 == 0:
                Parity = "even"
            else:
                Parity = "odd"
        print(f"Sum of the integers is {Sum} and it's {Parity}")
    return None


def main() -> None:
    # 1. Initialize
    IntegerList: list[int] = []
    # 2. Operate
    print("Program starting.")
    collectList(IntegerList)
    calculateSum(IntegerList)
    # 3. Cleanup
    IntegerList.clear()
    print("Program ending.")
    return None


main()
