########################################################
# Task: A8_T6
# Title: Scalable Vector Graphics
# Developer: Kaisa Juhola
# Date: 2024-11-14
########################################################
from svgwrite import Drawing
from svgwrite.shapes import Rect, Circle


def showOptions() -> None:
    print("Options:")
    print("1 - Draw square")
    print("2 - Draw circle")
    print("3 - Save svg")
    print("0 - Exit")
    return None


def askChoice() -> int:
    Choice = int(input("Your choice: "))
    return Choice


def askValue(PPrompt: str) -> float:
    Value = float(input(f"Insert {PPrompt} value: "))
    return Value


def drawSquare(PDwg: Drawing) -> None:
    print("Insert square")
    LE = float(input("- Left edge position: "))
    TE = float(input("- Top edge position: "))
    L = float(input("- Side length: "))
    Color = input("- Fill color: ")
    Stroke = input("- Stroke color: ")
    PDwg.add(Rect(insert=(LE, TE), size=(L, L), rx=None, ry=None,
                  stroke=Stroke, fill=Color))
    print()
    return None


def drawCircle(PDwg: Drawing) -> None:
    print("Insert circle")
    XC = float(input("- Center X coord: "))
    YC = float(input("- Center Y coord: "))
    Radius = float(input("- Radius: "))
    Color = input("- Fill color: ")
    Stroke = input("- Stroke color: ")
    PDwg.add(Circle(center=(XC, YC), r=Radius, stroke=Stroke, fill=Color))
    print()
    return None


def saveSvg(PDwg: Drawing) -> None:
    FileName = input("Insert filename: ")
    print(f"Saving file to \"{FileName}\"")
    Save = input("Proceed (y/n)?: ")
    if Save == "y":
        PDwg.saveas(FileName, pretty=True, indent=2)
        print("Vector saved successfully!\n")
    return None


def main() -> None:
    # 1. Initialize
    Dwg = Drawing()
    print("Program starting.")
    # 2. Operate
    while (True):
        showOptions()
        Choice = askChoice()
        if Choice == 0:
            print("Exiting program.\n")
            break
        elif Choice == 1:
            drawSquare(Dwg)
        elif Choice == 2:
            drawCircle(Dwg)
        elif Choice == 3:
            saveSvg(Dwg)
    # 3. Cleanup
    print("Program ending.")
    return None


main()
