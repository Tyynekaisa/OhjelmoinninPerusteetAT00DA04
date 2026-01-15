"""
File: A3_T5.py
Author: Kaisa Juhola
Date: 2024-09-20
Description: Temperature converter
"""
print ("Program starting.")

#MenuOptions
print("\nOptions:")
print("1 - Celcius to Fahrenheit")
print("2 - Fahrenheit to Celcius")
print("0 - Exit")

#User feed
Option=int(input("Your choice: "))

#What the program do
if Option == 1:
    Celcius=float(input("Insert the amount of Celcius: "))
    Fahrenheit=round((1.8*Celcius+32),1)
    print(f"{Celcius} °C equals to {Fahrenheit} °F")
    
elif Option == 2:
    Fahrenheit=float(input("Insert the amount of Fahrenheit: "))
    Celcius=round(((Fahrenheit-32)/1.8),1)
    print(f"{Fahrenheit} °F equals to {Celcius} °C")
    
elif Option == 0:   
    print("Exiting...")
else:
    print("Unknown option.")
print()
print ("Program ending.")
