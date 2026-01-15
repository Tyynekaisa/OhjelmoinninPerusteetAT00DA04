"""
File: A5_T4.py
Author: Kaisa Juhola
Date: 2024-10-04
Description: Multiple parameter
"""

def askDimension(PPrompt: str) -> float:
    Feed = float(input(f"Insert {PPrompt}: "))
    return Feed

def calcRectangleArea(Width: float, Height: float) -> float:
    Area = Width * Height
    return Area

def main() -> None:
    # 1 - Init
    print("Program starting.")
    # 2 - Operate
    Width = askDimension("width")
    Height = askDimension("height")
    Area = calcRectangleArea(Width, Height)
    print("")
    print(f"Area is {Area}²")
    # 3 - Clean
    print("Program ending.")
    return None

main()
