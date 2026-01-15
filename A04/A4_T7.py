"""
File: A4_T7.py
Author: Kaisa Juhola
Date: 2024-09-27
Description: Multiplicative persistency
"""
# 2.1 - Init
print("Program starting.")
# 2.2 - Operate
print("\nCheck multiplicative persistence.")
Number=int(input("Insert an integer: "))
List=[int(i) for i in str(Number)]
String1=""
Product=1
Steps=0

while True:
    if (Product == 0 or len(List) == 1):
        print("No more steps.")
        break
    else:
        for j in List[:-1]:
            String1 += str(j) +" * "
            Product *= j
        LastOne = List[-1]
        String1 += str(LastOne) + " ="
        Product *= LastOne
        print(String1, Product)
        List=[int(i) for i in str(Product)]
        String1=""
        Product=1
        Steps +=1

print()
print(f"This program took {Steps} step(s)")
print()


# 2.3 - Clean

print("Program ending.")
