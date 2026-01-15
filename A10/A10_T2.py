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
                Row = Line.rstrip()
                Value = int(Row)
                PValues.append(Value)
        Filehandle.close()
    except Exception:
        print("Could not read file \"{}\"".format(PFilename))
        sys.exit(1)  # 1 - virhetilanne
    return None


def sumOfValues(PNumbers: list[int]) -> int:
    Sum = 0
    for Number in PNumbers:
        Sum += Number
    return Sum


def productOfValues(PNumbers: list[int]) -> int:
    Product = 0
    for i, Number in enumerate(PNumbers):
        if i == 0:
            Product = Number
        else:
            Product *= Number
    return Product


def printResult(PCalculation: str, PResult: int) -> None:
    print("# --- {} of numbers --- #".format(PCalculation))
    print(PResult)
    print("# --- {} of numbers --- #".format(PCalculation))
    return None


def main() -> None:
    # 1. Initialize
    Values: list[int] = []
    # 2. Operate
    print("Program starting.")
    Filename = input("Insert filename: ")
    readValues(Filename, Values)
    Sum = sumOfValues(Values)
    printResult("Sum", Sum)
    Product = productOfValues(Values)
    printResult("Product", Product)
    # 3. Cleanup
    Values.clear()
    print("Program ending.")
    return None


main()
