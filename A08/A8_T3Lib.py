def readValues(PFilename: str, PValues: list[float]) -> None:
    FileHandle = open(PFilename, "r", encoding="UTF-8")
    Line = FileHandle.readline()
    while Line != "":
        if Line == "\n":
            Line = FileHandle.readline()
            continue
        Value = float(Line.strip())
        PValues.append(Value)
        Line = FileHandle.readline()
    FileHandle.close()
    return None


def calculateSum(PValues: list[float]) -> float:
    Sum: float = 0
    for Value in PValues:
        Sum += Value
    return Sum


def calculateAverage(PValues: list[float]) -> float:
    Sum = calculateSum(PValues)
    Average = Sum / len(PValues)
    return Average
