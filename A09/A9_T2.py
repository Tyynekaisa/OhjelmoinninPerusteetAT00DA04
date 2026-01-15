########################################################
# Task: A9_T2
# Developer: Kaisa Juhola
# Title: Exit codes
# Date: 2024-11-18
########################################################

import sys


def main() -> None:
    # 1. Initialize
    # 2. Operate
    print("Program starting.")
    Feed = input("Insert exit code(0-255): ")
    try:
        ExitCode = int(Feed)
        if ExitCode == 0:
            print("Clean exit")
            sys.exit(0)
        else:
            print("Error code")
            sys.exit(ExitCode)
    except Exception:  # Käsitellään kaikki virheet
        print("Error code")
        sys.exit(1)
    # 3. Cleanup
    print("Program ending.")
    return None


main()
