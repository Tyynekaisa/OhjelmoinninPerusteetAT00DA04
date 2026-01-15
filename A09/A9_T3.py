########################################################
# Task: A9_T3
# Developer: Kaisa Juhola
# Title: File exists
# Date: 2024-11-18
########################################################
import sys


def readLines(PFileName: str, PLines: list[str]) -> None:
    try:
        # 1. Open Filehandle
        Filehandle = open(PFileName, 'r', encoding="UTF-8")
        # 2. Read lines (line by line)
        while True:
            Line = Filehandle.readline()
            if Line == '':
                break
            PLines.append(Line.strip())
        # 3. Close Filehandle
        Filehandle.close()
    except FileNotFoundError:
        print("Couldn't read file \"{}\".".format(PFileName))
        sys.exit(1)  # error code 1
    # except Exception:
        # print("Couldn't read file \"{}\"".format(PFileName))
    return None


def main() -> None:
    # 1. Initialize
    Lines: list[str] = []
    # 2. Operate
    print("Program starting.")
    Filename = input("Insert filename: ")
    readLines(Filename, Lines)
    print("## {} ##".format(Filename))
    for Line in Lines:
        print(Line)
    print("## {} ##".format(Filename))
    # 3. Cleanup
    Lines.clear()
    print("Program ending.")
    return None


main()
