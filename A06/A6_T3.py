"""
File: A6_T3.py
Author: Kaisa Juhola
Date: 2024-10-11
Description: Copy Text File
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
    print("This program can copy a file.")
    SourceFile = input("Insert source filename: ")
    DestFile = input("Insert destination filename: ")
    print(f"Reading file '{SourceFile}' content.")
    Content = readFile(SourceFile)
    print("File content ready in memory.")
    print(f"Writing content into file '{DestFile}'.")
    writeFile(DestFile, Content)
    print("Copying operation complete.")
    # 3. Cleanup
    print("Program ending.")
    return None


main()
