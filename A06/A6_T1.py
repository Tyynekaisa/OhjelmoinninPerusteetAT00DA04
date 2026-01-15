"""
File: A6_T1.py
Author: Kaisa Juhola
Date: 2024-10-11
Description: Read Text File
"""


# Funktions
def readFile(PFileName: str) -> str:

    Content = ""
    # Open FileHandle
    FileHandle = open(PFileName, "r", encoding="UTF-8")
    # Read FileHandle
    Content = FileHandle.read()
    # Close Filehandle
    FileHandle.close()
    return Content


# Main program definition
def main() -> None:

    # 1. Initialize
    print("Program starting.")
    # 2. Operate
    print("This program can read a file.")
    FileName = input("Insert filename: ")
    Content = readFile(FileName)
    print(f"#### START \"{FileName}\" ####")
    print(Content)
    print(f"#### END \"{FileName}\" ####")
    # 3. Cleanup
    print("Program ending.")
    return None


main()
