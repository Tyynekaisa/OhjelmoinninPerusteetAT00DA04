"""
File: A3_T7.py
Author: Kaisa Juhola
Date: 2024-09-21
Description: Decision trees
"""
print("Program starting.")
print("Testing decision structures.")

Value=int(input("Insert an integer: "))

#Main menu
print("Options:")
print("1 - In one multi-branched decision")
print("2 - In multiple independent if-statements")
print("0 - Exit")

Choice=int(input("Your choice: "))

#Decision tree main
if Choice == 1:
    print("Using one multi-branched decision structure.")
    #Multi-branced decision structure
    if Value >= 400:
        Value += 44
    elif Value >= 200:
        Value += 22
    elif Value >= 100:
        Value += 11
    print("Result is " +str(Value))
elif Choice == 2:
    print("Using multiple independent if-statements structure.")
    #Multible indepent if-statements
    if Value >= 400:
        Value += 44
    if Value >= 200:
        Value += 22
    if Value >= 100:
        Value += 11
    print("Result is " +str(Value))
elif Choice == 0:
    print("Exiting...")
else:
    print("Unknown option.")
print()
print("Program ending.")


        
