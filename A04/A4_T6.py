"""
File: A4_T6.py
Author: Kaisa Juhola
Date: 2024-09-27
Description: Collatz Conjecture
"""
# 2.1 - Init
print("Program starting.")
# 2.2 - Operate
Number=int(input("Insert a positive integer: "))

String=str(Number)
Steps=0
while True:
    if Number == 1:
        break
    elif Number%2==0: #even
        Number=int(Number/2)
        String += " -> "+ str(Number)
        Steps += 1
    elif Number%2==1: #odd
        Number=int(Number*3+1)
        String += " -> "+ str(Number)
        Steps += 1


print(String)
print(f"Sequence had {Steps} total steps.")
print()

# 2.3 - Clean
print("Program ending.")