"""
File: A4_T2.py
Author: Kaisa Juhola
Date: 2024-09-27
Description: For-loop 2
"""
# 2.1 - Init
print("Program starting.")
# 2.2 - Operate
print()
Value1=int(input("Insert starting value: "))
Value2=int(input("Insert stopping value: "))
print()

print("Starting for-loop:")
String1=""
for i in range (Value1, Value2+1):
    if i == Value2:
        String1 += str(i)
    else:
        String1 += str(i) + " "
print(String1)
    

print()

# 2.3 - Clean
print("Program ending.")
