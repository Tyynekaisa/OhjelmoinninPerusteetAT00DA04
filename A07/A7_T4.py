"""
File: A7_T4.py
Author: Kaisa Juhola
Date: 2024-11-05
Description: Timestamp dataclass
"""
SEPARATOR = ";"


class TIMESTAMP:
    weekday: str = ""
    hour: str = ""
    consumption: float = 0.0
    price: float = 0.0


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


def displayResults(PTimestamps: list[TIMESTAMP]) -> None:
    print("Electricity usage:")
    for Stamp in PTimestamps:
        Day = Stamp.weekday
        Hour = Stamp.hour + ":00"
        Price = float(Stamp.price)
        Cons = float(Stamp.consumption)
        Total = Price * Cons
        print(f" - {Day} {Hour}, price {Price:.2f}, "
              f"consumption {Cons:.2f} kWh, total {Total:.2f} €")
    return None


def main() -> None:
    # 1. Initialise
    Timestamps: list[TIMESTAMP] = []
    # 2. Operate
    print("Program starting.")
    FileName = input("Insert filename: ")
    readFile(FileName, Timestamps)
    displayResults(Timestamps)
    # 3. Cleanup
    Timestamps.clear()
    print("Program ending.")
    return None


main()
