########################################################
# Task: A9_T6
# Developer: Kaisa Juhola
# Title: Save before exit
# Date: 2024-11-19
########################################################
def showMainMenu() -> None:
    print("Options:")
    print("1 - Insert line")
    print("2 - Save lines")
    print("0 - Exit")
    return None


def askChoice() -> int:
    Feed = input("Your choice: ")
    if Feed.isdecimal() is False:
        Choice = 3
    else:
        Choice = int(Feed)
    if Choice < 0 or Choice > 2:
        print("Unknown option!")
    return Choice


def writeFile(PLines: list[str]) -> None:
    Filename = input("Insert filename: ")
    Filehandle = open(Filename, "w")
    Filehandle.writelines(PLines)
    Filehandle.close()
    return None


def insertLine(Plines: list[str]) -> None:
    Line = input("Insert text: ")
    Plines.append(Line + "\n")
    return None


def main() -> None:
    # 1. Initialize
    Lines: list[str] = []
    # 2. Operate
    print("Program starting.")
    while True:
        showMainMenu()
        try:
            Choice = askChoice()
            if Choice == 0:
                break
            elif Choice == 1:
                insertLine(Lines)
            elif Choice == 2:
                writeFile(Lines)
        except KeyboardInterrupt:
            if len(Lines) > 0:
                print("Keyboard interrupt and unsaved progress!")
                Save = input("Save before quit(y/n)?: ")
                if Save == "y":
                    writeFile(Lines)
            else:
                print("Closing suddenly.")
            break
        print()
    Lines.clear()
    print("Program ending.")
    return None


main()
