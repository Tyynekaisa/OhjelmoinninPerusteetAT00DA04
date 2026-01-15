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
                Row = Line.rstrip()  # Poistetaan rivinvaihtomerkki ja mahdolliset välilyönnit
                Value = int(Row) 
                PValues.append(Value)
        Filehandle.close()  # vapautetaan varatut resurssit takaisin järjestelmälle
    except Exception:
        print("Could not read file \"{}\"".format(PFilename))
        sys.exit(1)  # 1 - virhetilanne
    return None


def main() -> None:
    # 1. Initialize
    Values: list[int] = []
    # 2. Operate
    print("Program starting.")
    Filename = input("Insert filename: ")
    readValues(Filename, Values)
    print(Values)
    # 3. Cleanup
    Values.clear()
    print("Program ending.")
    return None


main()
