import random
from extra_funcs import wait_for_enter_key

# Character Info
class Player:
    playerOptions = [
        "Attack",
        "Defend",
        "Run"
    ]
    optionsNum = len(playerOptions)
    def __init__(self, name="ozuQ", hp=100, charClass="None", gender="None"):
        self.name = name
        self.hp = hp
        self.charClass = charClass
        self.gender = gender

    def attack(self, attackName):
        print(f"{self.name} uses {attackName}")

    def show_char_info(self):
        print("\nCharacter Information:\n")
        print(self.name)
        print(self.gender)
        print(self.charClass)
        # Waits for the enter key to exit into the main
        # game loop
        wait_for_enter_key()
        print("Returning...")

class Enemy:
    enemyOptions = [
        1,2,3,4
    ]
    def __init__(self, name="ozuQ", hp=100, enemType="None", isShiny=False):
        self.name = name
        self.hp = hp
        self.enemType = enemType
        self.isShiny = isShiny

    def attack(self, attackName):
        print(f"{self.name} uses {attackName}")

def create_character(player1):
    if not player1 == None:
        print("\nYou already made a hero. Try starting the game.")
        wait_for_enter_key()
        return player1
    player1 = Player()
    print("\nWelcome to Character Creation!\n")
    player1.name = input("Enter a hero name... ")
    player1.gender = input("What is your hero's gender? ")
    player1.charClass = input("What is your hero's class? ")
    return player1

def create_enemy():
    randShiny = random.randint(1, 10)
    enemy = Enemy()
    enemy.hp = 120
    enemy.enemType = "Slime"
    if randShiny >= 9:
        enemy.isShiny = True
    return enemy   