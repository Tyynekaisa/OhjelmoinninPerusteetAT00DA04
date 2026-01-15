"""
File: A3_T1.py
Author: Kaisa Juhola
Date: 2024-09-20
Description: If-statements
"""
print ("Program starting.")
print ("Insert two integers.")
Int1=int(input("Insert first integer: "))
Int2=int(input("Insert second integer: "))
print ("Comparing inserted integers.")
if Int1==Int2:
    print ("Integers are the same")

elif Int1>Int2:
        print ("First integer is greater.")

else:
    print ("Second integer is greater.")

print ("\nAdding integers together")
Sum=Int1+Int2

print (f"{Int1} + {Int2} = {Sum}")

print ("\nChecking the parity of the sum...")

if Sum%2 == 0:
    parity = "even"
else:
    parity = "odd"

print (f"Sum is {parity}.")
print ("Program ending.")
