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
