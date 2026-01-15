import matplotlib.pyplot as plt
import P10_HLib


def plotNumbers(PNumbers: list[int], PTitle: str) -> None:
    xAxis = [(i + 1) for i in range(len(PNumbers))]
    plt.plot(xAxis, PNumbers)  # y-akseli on numerot listassa
    plt.ylabel("Value")
    plt.title(PTitle)
    plt.show()
    # plt.savefig(PTitle + '.png')
    return None


def bubbleSort(PValues: list[int]) -> None:
    """Bubblesort algorithm - Ascending"""
    ListSize = len(PValues)
    for i in range(ListSize):  # Käydään useasti listaa läpi
        Remaining = ListSize - i - 1  # Viimeinen vertailu ei mene yli listasta
        for j in range(0, Remaining):
            CurrentValue = PValues[j]  # Lukema joka on tällä hetkellä tarkkailussa
            NextValue = PValues[j + 1]  # Seuraava lukema
            if CurrentValue < NextValue:  # ASCending
                PValues[j] = NextValue
                PValues[j + 1] = CurrentValue
    return None


def main() -> None:
    # 1. Initialize
    Values: list[int] = []
    Sorted: list[int] = []
    # 2. Operate
    print("Program starting.")
    Filename = input("Insert filename: ")
    P10_HLib.readValues(Filename, Values)
    #  plotNumbers(Values, "Raw")
    bubbleSort(Values)  # Consider deep copy
    plotNumbers(Values, "Sorted")
    # 3. Cleanup
    Values.clear()
    Sorted.clear()
    print("Program ending.")
    return None


main()

# 1. VENV asennus
# python -m venv .venv
# 2. VENV Käyttöönotto
# Windows: source .venv/Scripts/activate
# Mac/Linux: source .venv/bin/activate
# 3. Paketin asennus venviin
# pip install matplotlib
# 4. VENV sulkeminen
# deactivate
