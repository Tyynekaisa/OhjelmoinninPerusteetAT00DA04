"""
File: A3_T2.py
Author: Kaisa Juhola
Date: 2024-09-20
Description: String comparisons
"""
print ("Program starting.")
print ("String comparisons")
WordFirst=input("Insert first word: ")
Character=input("Insert a character: ")

if Character in WordFirst:
    print(f"Word \"{WordFirst}\" contains character \"{Character}\"")
else:
    print(f"Word \"{WordFirst}\" doesn't contain character \"{Character}\"")

WordSecond=input("Insert second word: ")

if WordFirst == WordSecond:
    print(f"Both inserted words are the same alphabetically, \"{WordFirst}\"")
elif WordFirst<WordSecond:
    print(f"The first word \"{WordFirst}\" is before the second word \"{WordSecond}\" alphabetically.")
else:
    print(f"The second word \"{WordSecond}\" is before the first word \"{WordFirst}\" alphabetically.")

print ("Program ending.")
