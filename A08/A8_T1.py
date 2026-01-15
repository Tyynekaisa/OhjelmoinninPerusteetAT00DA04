########################################################
# Task: A8_T1
# Title: Pause
# Developer: Kaisa Juhola
# Date: 2024-11-08
########################################################
import time


def main() -> None:
    # 1. Initialize
    print("Program starting.")
    # 2. Operate
    while (True):
        print("Options:")
        print("1 - Set pause duration")
        print("2 - Activate pause")
        print("0 - Exit")
        try:
            Choice = int(input("Your choice: "))
            if Choice == 0:
                print("Exiting program.\n")
                break
            elif Choice == 1:
                Duration = float(input("Insert pause duration (s): "))
            elif Choice == 2:
                try:
                    print("Pausing for {} seconds.".format(Duration))
                    time.sleep(Duration)
                    print("Unpaused.")
                except Exception:
                    print("Pause is not set.")
                    print("Set pause first.\n")
                    continue
        except Exception:
            print("Unknown option!\n")
            continue
        print()
    # 3. Cleanup
    print("Program ending.")
    return None


main()
