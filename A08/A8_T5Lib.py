FILENAME = "credentials.txt"


def readFile(PUserList: list[str]) -> None:
    PUserList.clear()
    FileHandle = open(FILENAME, "r", encoding="UTF-8")
    Line = FileHandle.readline()
    while Line != "":
        if Line == "\n":
            Line = FileHandle.readline()
            continue
        PUserList.append(Line.strip())
        Line = FileHandle.readline()
    FileHandle.close()
    return None


def appendFile(PUserString: str) -> None:
    FileHandle = open(FILENAME, "a", encoding="UTF-8")
    FileHandle.write(PUserString)
    FileHandle.close()
    return None


def appendUser(PUserList: list[str],
               PName: str, PPasswd: str) -> None:
    id = giveNextID(PUserList)
    User = f"{id};{PName};{PPasswd}\n"
    appendFile(User)
    return None


def giveNextID(PUserlist: list[str]) -> int:
    readFile(PUserlist)
    nextid: int = len(PUserlist)
    return nextid


def testPasswd(PName: str, PPasswd: str, PUserList: list[str]) -> int:
    readFile(PUserList)
    Testi: int = 0
    for User in PUserList:
        Cells = User.split(";")
        if Cells[1] == PName:
            if Cells[2] == PPasswd:
                Testi = 1
    return Testi


def showProfile(PName: str, PUserList: list[str]) -> None:
    id = getUserId(PName, PUserList)
    print(f"Profile ID {id} - {PName}\n")
    return None


def getUserId(PName: str, PUserList: list[str]) -> int:
    readFile(PUserList)
    for User in PUserList:
        Cells = User.split(";")
        if Cells[1] == PName:
            id = int(Cells[0])
    return id


def changePasswd(PName: str, PNewPasswd: str, PUserList: list[str]) -> None:
    id = getUserId(PName, PUserList)
    FileHandle = open(FILENAME, "r", encoding="UTF-8")
    lines = FileHandle.readlines()
    FileHandle.close()
    lines[id] = f"{id};{PName};{PNewPasswd}\n"  # vaihdetaan koko rivi
    FileHandle = open(FILENAME, "w", encoding="UTF-8")
    FileHandle.writelines(lines)
    FileHandle.close()
    return None
