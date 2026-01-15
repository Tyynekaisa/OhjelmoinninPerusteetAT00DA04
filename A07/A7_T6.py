"""
File: A7_T6.py
Author: Kaisa Juhola
Date: 2024-11-05
Description: Rock Paper Scissors
"""
import random
random.seed(1234)

# Vakiot
RPS = ("rock", "paper", "scissors")
BOT = "RPS-3PO"


# Functions
def showMenu() -> None:
    print("\nOptions:")
    print("1 - Rock")
    print("2 - Paper")
    print("3 - Scissors")
    print("0 - Quit game")
    return None


def drawRock() -> None:
    print()
    print("    _______")
    print("---'   ____)")
    print("      (_____)")
    print("      (_____)")
    print("      (____)")
    print("---.__(___)")
    print()
    return None


def drawPaper() -> None:
    print()
    print("     _______")
    print("---'    ____)____")
    print("           ______)")
    print("          _______)")
    print("         _______)")
    print("---.__________)")
    print()


def drawScissors() -> None:
    print()
    print("    _______")
    print("---'   ____)____")
    print("          ______)")
    print("       __________)")
    print("      (____)")
    print("---.__(___)")
    print()
    return None


def drawResults(Player: str, Bot: str, PPlayerChoice: int,
                PBotChoice: int) -> None:
    print("#########################")
    print(f"{Player} chose {RPS[PPlayerChoice - 1]}.")
    if PPlayerChoice == 1:
        drawRock()
    elif PPlayerChoice == 2:
        drawPaper()
    else:
        drawScissors()
    print("#########################")
    print(f"{Bot} chose {RPS[PBotChoice - 1]}.")
    if PBotChoice == 1:
        drawRock()
    elif PBotChoice == 2:
        drawPaper()
    else:
        drawScissors()
    print("#########################")
    return None


def playGame(Player: str, Bot: str, PlayerResults: list,
             BotResults: list) -> None:
    while (True):
        showMenu()
        PChoice = int(input("Your choice: "))
        if (PChoice == 0):
            break
        else:
            print("Rock! Paper! Scissors! Shoot!\n")
            BChoice = random.randint(1, 3)
            if PChoice == BChoice:
                PlayerResults[2] += 1
                BotResults[2] += 1
                Result = f"Draw! Both players chose {RPS[PChoice - 1]}."
            else:
                if (PChoice == 1 and
                    BChoice == 2) or (PChoice == 2
                                      and BChoice == 3) or (PChoice == 3
                                                            and BChoice == 1):
                    Winner = Bot
                    Loser = Player
                    BotResults[0] += 1
                    PlayerResults[1] += 1
                    WinChoice = RPS[BChoice - 1]
                    LosChoice = RPS[PChoice - 1]
                else:
                    Winner = Player
                    Loser = Bot
                    BotResults[1] += 1
                    PlayerResults[0] += 1
                    WinChoice = RPS[PChoice - 1]
                    LosChoice = RPS[BChoice - 1]
                Result = f"{Winner} {WinChoice} beats {Loser} {LosChoice}."
        drawResults(Player, Bot, PChoice, BChoice)
        print()
        print(Result)
    return None


def showResults(Plr: str, Bot: str, PRes: list, BRes: list) -> None:
    print()
    print("Results:")
    print(f"{Plr} - wins ({PRes[0]}), losses ({PRes[1]}), draws ({PRes[2]})")
    print(f"{Bot} - wins ({BRes[0]}), losses ({BRes[1]}), draws ({BRes[2]})")
    print()
    return None


def main() -> None:
    # 1. Initialize
    PlayerResults = [0, 0, 0]
    OpponentResults = [0, 0, 0]
    # 2. Operate
    print("Program starting.")
    print("Welcome to the rock-paper-scissors game!")
    Name = input("Insert player name: ")
    print(f"Welcome {Name}!")
    print(f"Your opponent is {BOT}.")
    print("Game starts...")
    playGame(Name, BOT, PlayerResults, OpponentResults)
    showResults(Name, BOT, PlayerResults, OpponentResults)
    # 3. Cleanup
    PlayerResults.clear()
    OpponentResults.clear()
    print("Program ending.")
    return None


main()
