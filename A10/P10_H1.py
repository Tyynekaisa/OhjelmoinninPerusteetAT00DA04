import P10_HLib


def sumOfNumbers(PNumbers: list[int|float]) -> int|float:
    Sum = 0
    for Number in PNumbers:
        Sum += Number
    return Sum


def productOfNumbers(PNumbers: list[int|float]) -> int|float:
    Product = 0
    # if len(PNumbers) > 0:  # tarkistaa onko listassa alkioita
    #   Product = PNumbers[0]  # alustaa ensimmäisellä alkiolla
    for i, Number in enumerate(PNumbers):
        if i == 0:
            Product = Number
        else:
            Product *= Number
    return Product


def main() -> None:
    # 1. Initialize
    Values: list[int] = []
    # 2. Operate
    print("Program starting.")
    Filename = input("Insert filename: ")
    P10_HLib.readValues(Filename, Values)
    # print(Values)
    Sum = sumOfNumbers(Values)
    Product = productOfNumbers(Values)
    print("Sum of numbers is {}.".format(Sum))
    print("Product of numbers is {}.".format(Product))
    # 3. Cleanup
    Values.clear()
    print("Program ending.")
    return None


main()
