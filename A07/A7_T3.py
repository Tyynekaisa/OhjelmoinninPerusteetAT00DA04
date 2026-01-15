"""
File: A7_T3.py
Author: Kaisa Juhola
Date: 2024-11-05
Description: Timestamp analysis
"""
WEEKDAYS: tuple[str] = ("Monday", "Tuesday", "Wednesday",
                        "Thursday", "Friday", "Saturnday", "Sunday")


def readFile(PFilename: str, PRows: list[str]) -> None:
    print('Reading file "{}".'.format(PFilename))
    PRows.clear()
    FileHandle = open(PFilename, "r", encoding="UTF-8")
    FileHandle.readline()  # 2.1. Skip first line (header row)
    Line = FileHandle.readline()
    while Line != "":
        if Line == "\n":
            Line = FileHandle.readline()
            continue
        PRows.append(Line.strip())
        Line = FileHandle.readline()
    FileHandle.close()
    return None


def analyseTimestamps(PRows: list[str], PResults: list[str]) -> None:
    print("Analysing timestamps.")
    WeekdayTimestampAmount: list[int] = [0, 0, 0, 0, 0, 0, 0]
    for i in range(len(PRows)):
        for j in range(len(WEEKDAYS)):
            if PRows[i].startswith(WEEKDAYS[j]):
                WeekdayTimestampAmount[j] += 1
    for i in range(len(WeekdayTimestampAmount)):
        Result: str = f" - {WEEKDAYS[i]} {WeekdayTimestampAmount[i]} stamps"
        PResults.append(Result)
    WeekdayTimestampAmount.clear()
    return None


def displayResults(PResults: list[str]) -> None:
    print("Displaying results.")
    print("### Timestamp analysis ###")
    for i in range(len(PResults)):
        print(PResults[i])
    print("### Timestamp analysis ###")
    return None


def main() -> None:
    # 1. Initialise
    Rows: list[str] = []
    Results: list[str] = []
    # 2. Operate
    print("Program starting.")
    FileName = input("Insert filename: ")
    readFile(FileName, Rows)
    analyseTimestamps(Rows, Results)
    displayResults(Results)
    # 3. Cleanup
    Rows.clear()
    Results.clear()
    print("Program ending.")
    return None


main()
