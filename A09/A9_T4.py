########################################################
# Task: A9_T4
# Developer: Kaisa Juhola
# Title: Reasonable celsius
# Date: 2024-11-18
########################################################
TEMP_MIN = -273.15
TEMP_MAX = 10000


def collectCelsius() -> float:
    Feed = input("Insert Celsius: ")
    if Feed.lstrip("-+").isnumeric():
        Value = float(Feed)
        if (Value < TEMP_MIN) or (Value > TEMP_MAX):  # Raja-arvot
            raise Exception("{} temperature out of range.".format(Value))
    else:
        raise ValueError("could not convert string to float: '{}'".format(Feed)
                         )
    return Value


def main() -> None:
    # 1. Initialize
    # 2. Operate
    print("Program starting.")
    try:
        Temperature = collectCelsius()
        print("You inserted {} °C".format(Temperature))
    except ValueError as err:
        print(err)
    except Exception as err:
        print(err)
    # 3. Cleanup
    print("Program ending.")
    return None


main()
