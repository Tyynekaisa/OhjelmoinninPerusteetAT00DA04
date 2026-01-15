from datetime import datetime


def readTimestamps(PFilename: str, PTimestamps: list[datetime]) -> None:
    FileHandle = open(PFilename, "r", encoding="UTF-8")
    Line = FileHandle.readline()
    while Line != "":
        if Line == "\n":
            Line = FileHandle.readline()
            continue
        Timestamp = (Line.strip())
        DateTime = datetime.strptime(Timestamp, "%Y-%m-%dT%H:%M")
        PTimestamps.append(DateTime)
        Line = FileHandle.readline()
    FileHandle.close()
    return None


def calculateYears(PYear: int, PTimestamps: list[datetime]) -> int:
    Years: int = 0
    for DateTime in PTimestamps:
        if DateTime.year == PYear:
            Years += 1
    return Years


def calculateMonths(PMonth: str, PTimestamps: list[datetime]) -> int:
    Months = 0
    for DateTime in PTimestamps:
        if DateTime.strftime("%B").lower() == PMonth.lower():
            Months += 1
    return Months


def calculateWeekdays(PWeekday: str, PTimestamps: list[datetime]) -> int:
    Days = 0
    if PWeekday.lower() == "saturnday":
        PWeekday = "Saturday"
    for DateTime in PTimestamps:
        if DateTime.strftime("%A").lower() == PWeekday.lower():
            Days += 1
    return Days
