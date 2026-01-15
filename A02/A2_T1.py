"""
File: A2_T1.py
Author: Kaisa Juhola
Date: 2024-09-14
Description: Basic program structure
"""
# 2.1 - Init
print("Program starting.")
# 2.2 - Operate
Name = input("What is your name: ")
Number1 = float(input("Enter a floating point number: "))
Number2 = float(input("Enter second floating point number: "))
print(Name, "you gave numbers", Number1, "and", Number2)
Product=round(Number1*Number2, 2)
print("Multiplying first and second number will result in product", Product)
# 2.3 - Clean
print("Program ending.")
