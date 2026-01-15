"""
File: A2_T5.py
Author: Kaisa Juhola
Date: 2024-09-14
Description: String length and slicing
"""
# 2.1 - Init
print("Program starting.")
# 2.2 - Operate
string1=input("\nInsert a closed compound word: ")
reverse=string1[::-1]
lenght=len(string1)
lastCharacter=string1[lenght-1:lenght]

print("The word you inserted is '"+string1+"' and in reverse it is '"+reverse+"'.")
print("The inserted word length is", lenght)
print("Last character is '"+lastCharacter+"'\n")

print("Take substring from the inserted word by inserting...")
start=int(input("1) Starting point: "))
end=int(input("2) Ending point: "))
step=int(input("3) Step size: "))

substring=string1[start:end:step]

print("\nThe word '" + string1 + "' sliced to the defined substring is '" + substring + "'.")

# 2.3 - Clean
print("Program ending.")
