"""
File: A6_T7.py
Author: Kaisa Juhola
Date: 2024-10-13
Description: Messages from the Four Emperors
"""
# Constants
FILENAME = "player_progress.txt"
LOWER_ABC = "abcdefghijklmnopqrstuvwxyz"
UPPER_ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# Functions
def readMessage(PFileName: str) -> str:
    # Open FileHandle
    FileHandle = open(PFileName, "r", encoding="UTF-8")
    # Read FileHandle
    Content = FileHandle.readlines()
    Content.pop(0)
    Message = "".join(Content)
    # Close Filehandle
    FileHandle.close()
    return Message


def cipherText(PText: str) -> str:
    CipheredWord = ""
    for char in PText:
        if char in LOWER_ABC:
            CipheredWord += LOWER_ABC[(LOWER_ABC.index(char) + 13) % 26]
        elif char in UPPER_ABC:
            CipheredWord += UPPER_ABC[(UPPER_ABC.index(char) + 13) % 26]
        else:
            CipheredWord += char
    return CipheredWord


def readFirstLine(PFileName: str) -> str:
    # Open FileHandle
    FileHandle = open(PFileName, "r", encoding="UTF-8")
    # Read FileHandle
    Content = FileHandle.readlines()
    FirstLine = Content[0].strip()
    # Close Filehandle
    FileHandle.close()
    return FirstLine


def readLastLine(PFileName: str) -> list:
    # Open FileHandle
    FileHandle = open(PFileName, "r", encoding="UTF-8")
    # Read FileHandle
    Content = FileHandle.readlines()
    LastLine = Content[-1].strip()
    if LastLine == "":
        LastLine = Content[-2].strip()
    # Close Filehandle
    FileHandle.close()
    LogList = LastLine.split(";")
    return LogList


def appendFile(PFileName: str, PEvent: str) -> None:
    # 1. Open file handle in append mode
    Filehandle = open(PFileName, 'a', encoding="UTF-8")
    # 2. Append content
    Filehandle.write(PEvent)
    # 3. Save changes
    Filehandle.close()
    return None


def currentLocation(PLogList: list) -> int:
    Location = int(PLogList[0])
    return Location


def nextLocation(PLogList: list) -> int:
    NextLocation = int(PLogList[1])
    return NextLocation


def cipPassPhrase(PLogList: list) -> str:
    CipPassPhrase = PLogList[2]
    return CipPassPhrase


def shoutPassPhrase(PCipPassPhrase: str) -> str:
    PassPhrase = cipherText(PCipPassPhrase)
    return PassPhrase


def locations(PLocation: int) -> str:
    if PLocation == 0:
        Location = "home"
    elif PLocation == 1:
        Location = "Galba's palace"
    elif PLocation == 2:
        Location = "Otho's palace"
    elif PLocation == 3:
        Location = "Vitellius' palace"
    elif PLocation == 4:
        Location = "Vespasian's palace"
    else:
        Location = "unknown"
    return Location


def generateFileName(PLocation: int, PPassPhrase: str) -> str:
    FileName = f"{PLocation}-{PPassPhrase}.txt"
    return FileName


def generateCipFileName(PLocation: int, PPassPhrase: str) -> str:
    CipFileName = f"{PLocation}_{PPassPhrase}.gkg"
    return CipFileName


def writeFile(PFileName: str, PContent: str) -> None:
    # Open FileHandle
    FileHandle = open(PFileName, "w", encoding="UTF-8")
    # Write FileHandle
    FileHandle.write(PContent)
    # Close Filehandle
    FileHandle.close()
    return None


# Main program definition
def main() -> None:
    # 1. Initialize
    print("Travel starting.")
    # 2. Operate
    LogFile = str(FILENAME)
    LogList = readLastLine(LogFile)
    CurrentLocation = currentLocation(LogList)
    Start = locations(CurrentLocation)
    print(f"Currently at {Start}.")
    NextLocation = nextLocation(LogList)
    Next = locations(NextLocation)
    print(f"Travelling to {Next}...")
    print(f"...Arriving to the {Next}.")
    print("Passing the guard at the entrance.")
    CipPassPhrase = cipPassPhrase(LogList)
    PassPhrase = shoutPassPhrase(CipPassPhrase)
    CapitalPassPhrase = PassPhrase.capitalize()
    print(f"\"{CapitalPassPhrase}!\"")
    print("Looking for the message in the palace...")
    CipFileName = generateCipFileName(NextLocation, CipPassPhrase)
    FileName = generateFileName(NextLocation, PassPhrase)
    print("Ah, there it is! Seems cryptic.")
    CipheredMessage = readMessage(CipFileName)
    FirstLine = readFirstLine(CipFileName) + "\n"
    appendFile(LogFile, FirstLine)
    print("[Game] Progress autosaved!")
    print("Deciphering Emperor's message...")
    Message = cipherText(CipheredMessage)
    writeFile(FileName, Message)
    print("Looks like I've got now the plain version copy of the Emperor's message.")
    print("Time to leave...")
    # 3. Cleanup
    print("Travel ending.")
    return None


main()
