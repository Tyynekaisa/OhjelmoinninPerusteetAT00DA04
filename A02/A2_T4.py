"""
File: A2_T4.py
Author: Kaisa Juhola
Date: 2024-09-14
Description: Average and rounding
"""
# 2.1 - Init
print("Program starting.")
# 2.2 - Operate
print("Estimate how many minutes you spent on programming...\n")
t1=int(input("A1_T1: "))
t2=int(input("A1_T2: "))
t3=int(input("A1_T3: "))
t4=int(input("A1_T4: "))
t5=int(input("A1_T5: "))
t6=int(input("A1_T6: "))
t7=int(input("A1_T7: "))
print()
total=(t1+t2+t3+t4+t5+t6+t7)
fltotal=float(total)
average=round(fltotal/7, 2)
intaverage=round(average, ndigits=None)

print("In total you spent", total, "minutes on programming.")
print("Average per task was", average, "min and same rounded to the nearest integer", intaverage, "min.\n")
# 2.3 - Clean
print("Program ending.")
