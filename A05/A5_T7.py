"""
File: A5_T7.py
Author: Kaisa Juhola
Date: 2024-10-07
Description: Words in a string
"""
DELIMITER = ","

def collectWords() -> str:
    String = ""
    while True:
        Word = input("Insert word(empty stops): ")
        if Word == "":
            break
        else:
            String = String + Word + DELIMITER
    return String

def analyseWords(String: str) -> None:
    # Calculate the words in string
    WordsAmount = String.count(",")

    # Calculate characters in string
    NewString = String.replace(",", "")
    CharAmount = len(NewString)

    # Calculate the average word length
    AvgLength = CharAmount / WordsAmount
    print(f"- {WordsAmount} Words")
    print(f"- {CharAmount} Characters")
    print("- {:.2f} Average word length".format(AvgLength))

    return None

def main() -> None:
    # 1 - Init
    print("Program starting.")

    # 2 - Operate
    String = collectWords()
    analyseWords(String)

    # 3 - Clean
    print("Program ending.")
    return None

main()
