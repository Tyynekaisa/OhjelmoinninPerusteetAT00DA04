"""
File: A6_T5.py
Author: Kaisa Juhola
Date: 2024-10-12
Description: Number Analytics
"""


# Functions
def readFile(PFileName: str) -> list:
    ValueList = []
    # 1. Avataan tiedostokahva
    FileHandle = open(PFileName, "r", encoding="UTF-8")
    # 2. Luetaan tiedosto rivi kerrallaan
    Value = FileHandle.readline()
    while Value != "":
        ValueList.append(int(Value))
        Value = FileHandle.readline()
    # 3. Suljetaan tiedostokahva
    FileHandle.close
    return ValueList


def countValues(PList: list) -> int:
    Amount = len(PList)
    return Amount


def countSum(PList: list) -> int:
    Sum = 0
    for i in PList:
        Sum += i
    return Sum


def findGreatest(PList: list) -> int:
    Longest = max(PList)
    return Longest


def countAverage(Plist: list) -> float:
    Sum = countSum(Plist)
    Amount = countValues(Plist)
    Avg = Sum / Amount
    return Avg


def analyseNumbers(Plist: list) -> list:
    AnalyseList = []
    Amount = str(countValues(Plist))
    AnalyseList.append(Amount)
    Sum = str(countSum(Plist))
    AnalyseList.append(Sum)
    Greatest = str(findGreatest(Plist))
    AnalyseList.append(Greatest)
    Avg = countAverage(Plist)
    Avg = "{:.2f}".format(Avg)
    AnalyseList.append(Avg)
    return AnalyseList


def printResults(PAnalyzedList: list, PFileName: str) -> None:
    print("File \"" + PFileName + "\" results:")
    print("Count;Sum;Greatest;Average")
    ResultString = ""
    for i in PAnalyzedList:
        ResultString += str(i) + ";"
    ResultString = ResultString.rstrip(";")
    print(ResultString)
    print()
    return None


# Main program definition
def main() -> None:

    # 1. Initialize
    print("Program starting.")
    # 2. Operate
    FileName = input("Insert filename: ")
    ValueList = readFile(FileName)
    print("#### Number analysis - START ####")
    AnalyseList = analyseNumbers(ValueList)
    printResults(AnalyseList, FileName)
    print("#### Number analysis - END ####")
    # 3. Cleanup
    print("Program ending.")
    return None


main()
