"""
File: A7_T1.py
Author: Kaisa Juhola
Date: 2024-11-05
Description: Positive Integer Collector
"""


# Functions
def collectIntegers(PIntList: list[int]) -> None:
    print("Collect positive integers.")
    PIntList.clear()
    while (True):
        Integer = int(input("Insert positive integer(negative stops): "))
        if Integer < 0:
            print("Stopped collecting positive integers.")
            break
        else:
            PIntList.append(Integer)
    return None


def showIntegers(PIntList: list[int]) -> None:
    if len(PIntList) == 0:
        print("No integers to display.")
    else:
        print(f"Displaying {len(PIntList)}"
              " integers:")
        for i in range(len(PIntList)):
            Ordinal = i + 1
            Integer = PIntList[i]
            print(f"- Index {i} => Ordinal {Ordinal} => Integer {Integer}")
    return None


def main() -> None:
    # 1. Initialize
    IntegerList: list[int] = []
    # 2. Operate
    print("Program starting.")
    collectIntegers(IntegerList)
    showIntegers(IntegerList)
    # 3. Cleanup
    IntegerList.clear()
    print("Program ending.")
    return None


main()
