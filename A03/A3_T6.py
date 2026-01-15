"""
File: A3_T6.py
Author: Kaisa Juhola
Date: 2024-09-20
Description: Submenu
"""
print("Program starting.")
print("Welcome to the unit converter program!")
print("Follow the menu instructions below.")

#MainMenu
print("\nOptions:")
print("1 - Length")
print("2 - Weight")
print("0 - Exit")

#User feed
Feed=input("Your choice: ")
if Feed.isnumeric():
    Choice=int(Feed)
else:
    print("Unknown option.")
    Choice=0

#Directing to submenu
if Choice == 1: #submenu Length
    print("\nLength options:")
    print("1 - Meters to kilometers")
    print("2 - Kilometers to meters")
    print("0 - Exit")

    #User feed
    Feed=input("Your choice: ")
    if Feed.isnumeric():
        ChoiceSub=int(Feed)
    else:
        print("Unknown option.")
        ChoiceSub=0

    # Length Converters
    if ChoiceSub ==1:
        Meters=float(input("Insert meters: "))
        Kilometers=round((Meters/1000), 1)
        print(f"{Meters} m is {Kilometers} km")

    elif ChoiceSub ==2:
        Kilometers=float(input("Insert kilometers: "))
        Meters=round((Kilometers*1000), 1)
        print(f"{Kilometers} km is {Meters} m")

    elif ChoiceSub ==0:
        print("Exiting...")
        
    else:
        print("Unknown option.")

elif Choice == 2: #submenu Weight
    print("\nWeight options:")
    print("1 - Grams to pounds")
    print("2 - Pounds to grams")
    print("0 - Exit")

    #User feed
    Feed=input("Your choice: ")
    if Feed.isnumeric():
        ChoiceSub=int(Feed)
    else:
        print("Unknown option.")
        ChoiceSub=0

    #Weight Converters
    if ChoiceSub ==1:
        Grams=float(input("Insert grams: "))
        Pounds=round((0.0022046226*Grams), 4)
        print(f"{Grams} g is {Pounds} lb")

    elif ChoiceSub ==2:
        Pounds=float(input("Insert pounds: "))
        Grams=round((453.59237*Pounds), 1)
        print(f"{Pounds} lb is {Grams} g")

    elif ChoiceSub ==0:
        print("Exiting...")
        
    else:
        print("Unknown option.")

    
elif Choice == 0:   
    print("\nExiting...")
else:
    print("Unknown option.")
print()
print ("Program ending.")
