from extra_funcs import wait_for_enter_key

# Character Info
class Player:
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