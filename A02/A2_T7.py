"""
File: A2_T7.py
Author: Kaisa Juhola
Date: 2024-09-14
Description: Fahrenheit to Celcius
"""
# 2.1 - Init
print("Program starting.")
# 2.2 - Operate
fahrenheit=float(input("Insert fahrenheits: "))
celsius=round(((fahrenheit-32)/1.8), 1)
celsiusStr=str(celsius)
fahrenheitStr=str(fahrenheit)
print(fahrenheitStr + "°F is " + celsiusStr + "°C")

# 2.3 - Clean
print("Program ending.")
