"""
File: A6_T2.py
Author: Kaisa Juhola
Date: 2024-10-11
Description: Write text file
"""


# Funktions
def writeFile(PFileName: str, PContent: str) -> None:
    # Open FileHandle
    FileHandle = open(PFileName, "w", encoding="UTF-8")
    # Read FileHandle
    FileHandle.write(PContent)
    # Close Filehandle
    FileHandle.close()
    return None


# Main program definition
def main() -> None:

    # 1. Initialize
    print("Program starting.")
    # 2. Operate
    FirstName = input("Insert first name: ")
    LastName = input("Insert last name: ")
    FileName = input("Insert filename: ")
    Content = FirstName + "\n" + LastName + "\n"
    writeFile(FileName, Content)
    # 3. Cleanup
    print("Program ending.")
    return None


main()
