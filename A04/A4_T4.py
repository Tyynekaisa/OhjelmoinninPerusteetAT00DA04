"""
File: A4_T2.py
Author: Kaisa Juhola
Date: 2024-09-27
Description: Repetitive prompt
"""
# 2.1 - Init
print("Program starting.")
# 2.2 - Operate
print()

HowMany=0
String1=""
while True:
    Word=input("Insert word (empty stops): ")
    if Word=="":
        break
    else:
        HowMany +=1
        String1 += Word
Char=len(String1)
print()
print("You inserted:")
print(f"- {HowMany} words")
print(f"- {Char} characters")
print()

# 2.3 - Clean
print("Program ending.")
