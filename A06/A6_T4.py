"""
File: A6_T4.py
Author: Kaisa Juhola
Date: 2024-10-11
Description: String Analytics
"""


# Functions
def readFile(PFileName: str) -> str:
    Content = ""
    # 1. Avataan tiedostokahva
    FileHandle = open(PFileName, "r", encoding="UTF-8")
    # 2. Luetaan tiedosto rivi kerrallaan
    Line = FileHandle.readline()
    while Line != "":
        if Line == "\n":
            Line = FileHandle.readline()
            continue
        Content = Content + Line + ";"
        Line = FileHandle.readline()
    Content = Content.replace("\n", "")
    Content = Content.rstrip(";")
    # 3. Suljetaan tiedostokahva
    FileHandle.close
    return Content


def countNames(PContent: str) -> int:
    Amount = PContent.count(";") + 1
    return Amount


def countShortest(PNameList: list) -> int:
    LengthList = []
    for i in PNameList:
        Lenght = len(i)
        LengthList.append(Lenght)
    Shortest = min(LengthList)
    return Shortest


def countLongest(PNameList: list) -> int:
    LengthList = []
    for i in PNameList:
        Lenght = len(i)
        LengthList.append(Lenght)
    Longest = max(LengthList)
    return Longest


def countAverage(PNameList: list) -> float:
    Divider = len(PNameList)
    Sum = 0
    for i in PNameList:
        Lenght = len(i)
        Sum += Lenght
    Avg = Sum / Divider
    return Avg


# Main program definition
def main() -> None:

    # 1. Initialize
    print("Program starting.")
    # 2. Operate
    print("This program analyses a list of names from a file.")
    FileName = input("Insert filename to read: ")
    print(f"Reading names from \"{FileName}\".")
    Content = readFile(FileName)
    print("Analysing names...")
    Amount = countNames(Content)
    NameList = Content.split(";")
    Shortest = countShortest(NameList)
    Longest = countLongest(NameList)
    Avg = countAverage(NameList)
    print("Analysis complete!")
    print("#### REPORT BEGIN ####")
    print(f"Name count - {Amount}")
    print(f"Shortest name - {Shortest} chars")
    print(f"Longest name - {Longest} chars")
    print("Average name - {:.2f} chars".format(Avg))
    print("#### REPORT END ####")
    # 3. Cleanup
    print("Program ending.")
    return None


main()
