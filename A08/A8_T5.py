########################################################
# Task: A8_T5
# Title: Login and register
# Developer: Kaisa Juhola
# Date: 2024-11-09
########################################################
import A8_T5Lib
import hashlib

FILENAME = "credentials.txt"


def showMainMenu() -> None:
    print("Options:")
    print("1 - Login")
    print("2 - Register")
    print("0 - Exit")
    return None


def showUserMenu() -> None:
    print("User menu:")
    print("1 - View profile")
    print("2 - Change password")
    print("0 - Logout")
    return None


def askChoice() -> int:
    Choice = int(input("Your choice: "))
    return Choice


def askValue(PPrompt: str) -> float:
    Value = float(input(f"Insert {PPrompt} value: "))
    return Value


def main() -> None:
    # 1. Initialize
    UserList: list[str] = []
    print("Program starting.")
    # 2. Operate
    while (True):
        showMainMenu()
        Choice = askChoice()

        if Choice == 0:  # Exit
            print("Exiting program.\n")
            break

        elif Choice == 2:  # Register
            Name = input("Insert username: ")
            Passwd = input("Insert password: ")
            HashPasswd = hashlib.md5(Passwd.encode()).hexdigest()
            A8_T5Lib.appendUser(UserList, Name, HashPasswd)
            print("User registration completed!\n")

        elif Choice == 1:  # Login
            Name = input("Insert username: ")
            Passwd = input("Insert password: ")
            HashPasswd = hashlib.md5(Passwd.encode()).hexdigest()
            Testataan = A8_T5Lib.testPasswd(Name, HashPasswd, UserList)

            if (Testataan == 1):
                print("Authentication successful!\n")
                while (True):
                    showUserMenu()
                    Choice2 = askChoice()

                    if Choice2 == 0:  # logout
                        print("Logging out...\n")
                        break

                    elif Choice2 == 1:  # view profile
                        A8_T5Lib.showProfile(Name, UserList)

                    elif Choice2 == 2:  # change password
                        Passwd = input("Insert new password: ")
                        HashPasswd = hashlib.md5(Passwd.encode()).hexdigest()
                        A8_T5Lib.changePasswd(Name, HashPasswd, UserList)
                        print("Password changed.\n")
            else:
                print("Authentication failed!\n")
    # 3. Cleanup
    UserList.clear()
    print("Program ending.")
    return None


main()
