"""
File: A6_T6.py
Author: Kaisa Juhola
Date: 2024-10-13
Description: Cipher messages
"""
# Constants
LOWER_ABC = "abcdefghijklmnopqrstuvwxyz"
UPPER_ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# Functions
def collectText() -> list:
    Text = []
    while True:
        Word = input("Insert row(empty stops): ")
        if Word == "":
            break
        else:
            Text.append(Word)
    return Text


def cipherText(PTextList: list) -> list:
    CipheredText = []
    for word in PTextList:
        CipheredWord = ""
        for char in word:
            if char in LOWER_ABC:
                CipheredWord += LOWER_ABC[(LOWER_ABC.index(char) + 13) % 26]
            elif char in UPPER_ABC:
                CipheredWord += UPPER_ABC[(UPPER_ABC.index(char) + 13) % 26]
            else:
                CipheredWord += char
        CipheredText.append(CipheredWord)
    return CipheredText


def printList(PList: list) -> None:
    for i in PList:
        print(i)
    return None


def listToString(PList: list) -> str:
    CipheredString = "\n".join(PList)
    CipheredString += "\n"
    return CipheredString


def writeFile(PFileName: str, PContent: list) -> None:
    # Open FileHandle
    FileHandle = open(PFileName, "w", encoding="UTF-8")
    FileHandle.write(PContent)
    # Close Filehandle
    FileHandle.close()
    return None


# Main program definition
def main() -> None:

    # 1. Initialize
    print("Program starting.\n")
    # 2. Operate
    print("Collecting plain text rows for ciphering.")
    Text = collectText()
    print("\n#### Ciphered text ####")
    CipheredList = cipherText(Text)
    printList(CipheredList)
    print("\n#### Ciphered text ####")
    FileName = input("Insert filename to save: ")
    if FileName == "":
        print("File name not defined.")
        print("Aborting save operation.")
    else:
        CipheredString = listToString(CipheredList)
        writeFile(FileName, CipheredString)
        print("Ciphered text saved!")
    # 3. Cleanup
    print("Program ending.")
    return None


main()
