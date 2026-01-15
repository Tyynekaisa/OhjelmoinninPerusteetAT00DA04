"""
File: A7_T7.py
Author: Kaisa Juhola
Date: 2024-11-06
Description: Enigma machine
"""
ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"  # 26 aakkosta


def readFile(PFileName: str, PRotors: list) -> str:
    FileHandle = open(PFileName, "r", encoding="UTF-8")
    # Rotor 1
    Line1 = FileHandle.readline()
    Rotor1 = Line1.replace("Rotor1:", "")
    PRotors.append(Rotor1.strip())
    # Rotor 2
    Line2 = FileHandle.readline()
    Rotor2 = Line2.replace("Rotor2:", "")
    PRotors.append(Rotor2.strip())
    # Rotor 3
    Line3 = FileHandle.readline()
    Rotor3 = Line3.replace("Rotor3:", "")
    PRotors.append(Rotor3.strip())
    # Reflector
    Line4 = FileHandle.readline()
    PReflector = Line4.replace("Reflector:", "")
    return PReflector


def rotateWheels(PPositions: list) -> None:
    Notch = len(ALPHABETS)-1
    # Rotor 1
    if PPositions[0] == Notch:
        PPositions[0] = 0
        PPositions[1] += 1
    else:
        PPositions[0] += 1
    # Rotor 2
    if PPositions[1] == Notch:
        PPositions[1] = 0
        PPositions[2] += 1
    # Rotor 3
    if PPositions[2] == Notch:
        PPositions[2] = 0
    return None


def illuminateChar(PChar: str, PRotors: list, PPositions: list) -> str:
    Rotor1: str = PRotors[0]
    Rotor2: str = PRotors[1]
    Rotor3: str = PRotors[2]
    if PChar in ALPHABETS:
        # Rotate the wheels (positions)
        rotateWheels(PPositions)
        P1 = PPositions[0]
        P2 = PPositions[1]
        P3 = PPositions[2]
        Rotated1 = Rotor1[-P1:] + Rotor2[:-P1]
        Rotated2 = Rotor2[-P2:] + Rotor2[:-P2]
        Rotated2 = Rotor3[-P3:] + Rotor3[:-P3]

        A1 = ALPHABETS.index(PChar)
        
        # Rotor 1
        C1_1 = Rotated1[A1]
        # Rotor 2


        # Rotor 3

        # Reflector

        # Rotor 3

        # Rotor 2

        # Rotor 1
    else:
        ConvertedChar = PChar
    return ConvertedChar


def operateEnigma(PRotors: list[str], PPositions: list[int], PReflector: str) -> None:
    while (True):
        print(PRotors)
        print(PReflector)
        Row = input("Insert row (empty stops): ")
        # reset positions
        PPositions = [0, 0, 0]
        ConvRow = ""
        if (Row == ""):
            break
        else:
            for Char in Row:
                ConvChar = illuminateChar(Char, PRotors, PPositions)
                print(f"Character \"{Char}\" illuminated as \"{ConvChar}\"")
                ConvRow += ConvChar
            print(f"Converted row - \"{ConvRow}\".")
            print()
    return None


def main() -> None:
    FileName = input("Insert config(filename): ")
    Plugs = input("Insert plugs (y/n)?: ")
    if (Plugs == "n"):
        print("No extra plugs inserted.")
    # 1. Initialise
    Rotors: list[str] = []
    Positions: list[int] = []
    print("Enigma initialized.\n")
    # 2. Operate
    Reflector = readFile(FileName, Rotors)
    operateEnigma(Rotors, Positions, Reflector)

    # 3. Cleanup
    Rotors.clear()
    Positions.clear()
    print("Enigma closing.")
    return None


main()
