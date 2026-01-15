"""
File: A3_T3.py
Author: Kaisa Juhola
Date: 2024-09-20
Description: Menu program
"""
print ("Program starting.")
print ("This is a program with simple menu, where you can choose which operation the program performs.")
Name = input("Before the menu, please insert your name: ")
print("\nOptions:")
print("1 - Print welcome message")
print("0 - Exit")
Option=int(input("Your choice: "))
if Option == 1:
    print(f"Welcome {Name}!")
elif Option == 0:
    print("Exiting...")
else:
    print("Unknown option.")
print()
print ("Program ending.")
