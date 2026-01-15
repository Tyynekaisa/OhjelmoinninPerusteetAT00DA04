########################################################
# Task: A9_T5
# Developer: Kaisa Juhola
# Title: RGB
# Date: 2024-11-18
########################################################
VALUE_MIN = 0
VALUE_MAX = 255


def collectRGB(PColor: str) -> int:
    Feed = input("Insert {}: ".format(PColor))
    if Feed.isdigit():
        Value = int(Feed)
        if (Value < VALUE_MIN) or (Value > VALUE_MAX):  # Raja-arvot
            raise Exception("Value \"{}\" is out of the range {}-{}."
                            .format(Value, VALUE_MIN, VALUE_MAX))
    else:
        raise ValueError("\"{}\" is non-numeric value.".format(Feed)
                         )
    return Value


def main() -> None:
    # 1. Initialize
    Colors: list[str] = ["red", "green", "blue"]
    ColorsRGB: list[int] = []
    # 2. Operate
    print("Program starting.")
    for color in Colors:
        try:
            ColorRGB = collectRGB(color)
            ColorsRGB.append(ColorRGB)
        except ValueError as err:
            print(err)
            break
        except Exception as err:
            print(err)
            break
    if len(Colors) == len(ColorsRGB):
        print("RGB Details:")
        print("- {} {}".format(Colors[0].capitalize(), ColorsRGB[0]))
        print("- {} {}".format(Colors[1].capitalize(), ColorsRGB[1]))
        print("- {} {}".format(Colors[2].capitalize(), ColorsRGB[2]))
        print("- Hex #{:02x}{:02x}{:02x}".format(ColorsRGB[0], ColorsRGB[1],
                                                 ColorsRGB[2]))
    else:
        print("Couldn't perform the designed task due to the invalid input values.")
    # 3. Cleanup
    ColorsRGB.clear()
    print("Program ending.")
    return None


main()
