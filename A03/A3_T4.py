"""
File: A3_T4.py
Author: Kaisa Juhola
Date: 2024-09-20
Description: More menu options
"""
print ("Program starting.")
print ("This is a program with simple menu, where you can choose which operation the program performs.")
Name = input("Before the menu, please insert your name: ")

#MenuOptions
print("\nOptions:")
print("1 - Print welcome message")
print("2 - Print the name backwards")
print("3 - Print the first character")
print("4 - Show the amount of characters in the name")
print("0 - Exit")

#User feed
Option=int(input("Your choice: "))

#What the program do
if Option == 1:
    print(f"Welcome {Name}!")
elif Option == 2:
    NameBackwards=Name[::-1]
    print (f"Your name backwards is \"{NameBackwards}\"")
elif Option == 3:
    FirstChar = Name[0]
    print (f"The first character in name \"{Name}\" is \"{FirstChar}\"")
elif Option == 4:
    NameLength = len(Name)
    print (f"There are {NameLength} characters in the name \"{Name}\"")
elif Option == 0:   
    print("Exiting...")
else:
    print("Unknown option.")
print()
print ("Program ending.")
