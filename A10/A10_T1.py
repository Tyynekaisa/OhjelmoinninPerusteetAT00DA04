########################################################
# Task A10_T1
# Developer Kaisa Juhola
# Title Read and display data
# Date 2024-11-22
########################################################

import sys


def readValues(PFilename: str, PValues: list[int]) -> None:
    PValues.clear()
    try:
        Filehandle = open(PFilename, 'r', encoding="UTF-8")
        while True:
            Line = Filehandle.readline()
            if len(Line) == 0:  # Tiedosto päättyy
                break
            elif (Line == '\n'):  # Tyhjä rivi
                continue
            else:
                Row = Line.rstrip()  # Poistetaan rivinvaihtomerkki
                Value = int(Row)
                PValues.append(Value)
        Filehandle.close()
    except Exception:
        print("Could not read file \"{}\"".format(PFilename))
        sys.exit(1)  # 1 - virhetilanne
    return None


def printVertically(PValues: list[int]) -> None:
    ValuesStr = ""
    print("# --- Horizontally --- #")
    for Value in PValues:
        ValuesStr += str(Value) + ", "
    VerValues = ValuesStr.rstrip(", ")
    print(VerValues)
    print("# --- Horizontally --- #")
    return None


def printHorizontally(PValues: list[int]) -> None:
    print("# --- Vertically --- #")
    for Value in PValues:
        print(Value)
    print("# --- Vertically --- #")
    return None


def main() -> None:
    # 1. Initialize
    Values: list[int] = []
    # 2. Operate
    print("Program starting.")
    Filename = input("Insert filename: ")
    readValues(Filename, Values)
    printHorizontally(Values)
    printVertically(Values)

    # 3. Cleanup
    Values.clear()
    print("Program ending.")
    return None


main()
