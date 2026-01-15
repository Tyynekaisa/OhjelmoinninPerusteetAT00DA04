########################################################
# Task: A9_T1
# Developer: Kaisa Juhola
# Title: Faulty user input
# Date: 2024-11-18
########################################################

def main() -> None:
    # 1. Initialise
    Value = -1
    Sum = 0
    # 2. Operate
    print("Program starting.")
    print()
    while 0 != Value:
        Feed = input("Insert a floating-point value (0 to stop): ")
        try:
            Value = float(Feed)
            Sum += Value
        except Exception:
            print("Error! '{}' couldn't be converted to float.".format(Feed))
    print("\nFinal sum is {:.2f}".format(Sum))
    # 3. Cleanup
    print("Program ending.")
    return None


main()
