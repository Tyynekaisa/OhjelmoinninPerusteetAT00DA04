"""
File: A7_T5.py
Author: Kaisa Juhola
Date: 2024-11-05
Description: Electricity consumption
"""
SEPARATOR = ";"
WEEKDAYS: tuple[str] = ("Monday", "Tuesday", "Wednesday",
                        "Thursday", "Friday", "Saturnday", "Sunday")


class TIMESTAMP:
    weekday: str = ""
    hour: str = ""
    consumption: float = 0.0
    price: float = 0.0


class DAY_USAGE:
    weekday: str = ""
    usage: float = 0.0
    cost: float = 0.0


def readFile(PFilename: str, PTimestamps: list[TIMESTAMP]) -> None:
    print('Reading file "{}".'.format(PFilename))
    PTimestamps.clear()
    FileHandle = open(PFilename, "r", encoding="UTF-8")
    FileHandle.readline()  # 2.1. Skip first line (header row)
    Line = FileHandle.readline()
    while Line != "":
        if Line == "\n":
            Line = FileHandle.readline()
            continue
        Row = Line.rstrip()
        Cells = Row.split(SEPARATOR)
        Timestamp = TIMESTAMP()
        Timestamp.weekday = Cells[0]
        Timestamp.hour = Cells[1]
        Timestamp.consumption = float(Cells[2])
        Timestamp.price = float(Cells[3])
        PTimestamps.append(Timestamp)
        Cells.clear()
        Line = FileHandle.readline()
    FileHandle.close()
    return None


def analyzeTimestamp(PTimestamps: list[TIMESTAMP],
                     PDailyUsage: list[DAY_USAGE]) -> None:
    print("Analysing timestamps.")
    DailyUsage: float = 0.0
    DailyCost: float = 0.0
    for j in range(len(WEEKDAYS)):
        for i in range(len(PTimestamps)):
            if PTimestamps[i].weekday == WEEKDAYS[j]:
                DailyUsage += PTimestamps[i].consumption
                DailyCost += PTimestamps[i].consumption * PTimestamps[i].price
        DayUsage = DAY_USAGE()
        DayUsage.weekday = WEEKDAYS[j]
        DayUsage.usage = DailyUsage
        DayUsage.cost = DailyCost
        DailyUsage = 0
        DailyCost = 0
        PDailyUsage.append(DayUsage)
    return None


def displayResults(PDailyUsage: list[DAY_USAGE]) -> None:
    print("Displaying results.")
    print("### Electricity consumption summary ###")
    for Element in PDailyUsage:
        Day = Element.weekday
        Consumption = Element.usage
        Cost = Element.cost
        print(f" - {Day} usage {Consumption:.2f} kWh, cost {Cost:.2f} €")
    print("### Electricity consumption summary ###")
    return None


def main() -> None:
    # 1. Initialise
    Timestamps: list[TIMESTAMP] = []
    DailyUsage: list[DAY_USAGE] = []
    # 2. Operate
    print("Program starting.")
    FileName = input("Insert filename: ")
    readFile(FileName, Timestamps)
    analyzeTimestamp(Timestamps, DailyUsage)
    displayResults(DailyUsage)
    # 3. Cleanup
    Timestamps.clear()
    DailyUsage.clear()
    print("Program ending.")
    return None


main()
