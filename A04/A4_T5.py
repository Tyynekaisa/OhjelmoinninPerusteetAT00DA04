"""
File: A4_T5.py
Author: Kaisa Juhola
Date: 2024-09-27
Description: Break and continue
"""
# 2.1 - Init
print("Program starting.")
# 2.2 - Operate
print()

StartingPoint=int(input("Insert starting point: "))
StoppingPoint=int(input("Insert stopping point: "))
InspectionPoint=int(input("Insert inspection point: "))
print()

String1=""
String2=""
if (StoppingPoint <= StartingPoint):
    print("Starting point value must be less than the stopping point value.")
    if (InspectionPoint<StartingPoint or InspectionPoint>StoppingPoint):
        print("Inspection value must be within the range of start and stop.")
elif (InspectionPoint<StartingPoint or InspectionPoint>StoppingPoint):
    print("Inspection value must be within the range of start and stop.")
else:
    print("First loop - inspection with break:")
    for i in range (StartingPoint,StoppingPoint):
        if i == InspectionPoint:
            break
        elif i == InspectionPoint-1:
            String1 += str(i)
        else:
            String1 += str(i) + " "
    print(String1)
    print("Second loop - inspection with continue:")
    for i in range (StartingPoint,StoppingPoint):
        if i == InspectionPoint:
            continue
        elif i == StoppingPoint-1:
            String2 += str(i)
        else:
            String2 += str(i) + " "
    print(String2)

print()

# 2.3 - Clean
print("Program ending.")
