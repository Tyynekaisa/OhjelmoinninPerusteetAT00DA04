########################################################
# Task: A8_T7
# Title: Bestagons
# Developer: Kaisa Juhola
# Date: 2024-11-14
########################################################
from svgwrite import Drawing
from svgwrite.shapes import Rect, Circle, Polygon
from math import sqrt


def showOptions() -> None:
    print("Options:")
    print("1 - Draw square")
    print("2 - Draw circle")
    print("3 - Draw hexagon")
    print("4 - Save svg")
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


def drawHexagon(PDwg: Drawing) -> None:
    print("Insert hexagon details:")
    x = float(input("Middle point X: "))
    y = float(input("Middle point Y: "))
    r = float(input("Apothem length: "))
    Color = input("Insert fill: ")
    Stroke = input("Insert stroke: ")
    Points = calculateHexPoints(x, y, r)
    PDwg.add(Polygon(points=Points, stroke=Stroke, fill=Color))
    print()
    return None


def calculateHexPoints(X0: float, Y0: float, r: float) -> list:
    R = (2 * r) / sqrt(3)
    PX1 = round(X0 + (R / 2))
    PY1 = round(Y0 - r)
    PX2 = round(X0 + R)
    PY2 = round(Y0)
    PX3 = round(X0 + (R / 2))
    PY3 = round(Y0 + r)
    PX4 = round(X0 - (R / 2))
    PY4 = round(Y0 + r)
    PX5 = round(X0 - R)
    PY5 = round(Y0)
    PX6 = round(X0 - (R / 2))
    PY6 = round(Y0 - r)
    Points: list[tuple] = [
        (PX1, PY1),
        (PX2, PY2),
        (PX3, PY3),
        (PX4, PY4),
        (PX5, PY5),
        (PX6, PY6)
    ]
    return Points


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
            drawHexagon(Dwg)
        elif Choice == 4:
            saveSvg(Dwg)
    # 3. Cleanup
    print("Program ending.")
    return None


main()
