import readchar
# Title Settings
TITLEWIDTH = 30
TITLETEXT = "RPG"
TITLEBORDER = "=" * TITLEWIDTH
# Menu Settings
MENUITEMS = 3
MENUWIDTH = 25
MENUCHARHOR = "-"
MENUCHARVER = "|"
MENUBORDER = MENUCHARHOR * MENUWIDTH
menu = [
    "1. Start Game",
    "2. Character Info",
    "3. Exit"
]
# Character Info
class Player:
    def __init__(self, name, hp, charClass, gender):
        self.name = name
        self.hp = hp
        self.charClass = charClass
        self.gender = gender
    def attack(self, attackName):
        print(f"{self.name} uses {attackName}")
# Displaying Title and Menu
def display_title():
    print("\n")
    print(TITLEBORDER)
    print(TITLETEXT.center(TITLEWIDTH))
    print(TITLEBORDER, "\n")
def display_menu():
    print(MENUBORDER)
    for i in range(MENUITEMS):
        print(f"{MENUCHARVER} {menu[i].ljust(MENUWIDTH - 4)} {MENUCHARVER}")
    print(MENUBORDER, "\n")
# Display Menu
def menu_option():
    display_title()
    display_menu()
    checking = True
    # Just makes sure that the user input cannot be invalid
    # This includes strings and numbers out of range
    while checking:
        try:
            option = int(input("Select an option (1-3) "))
            if option <= MENUITEMS and option > 0:
                checking = False
            else:
                print("Option out of range!")
        except ValueError:
            print("Invalid input!")
    return option

def start_game():
    print("\nStarting game...\n")

def display_character_info():
    print("Character Information:\n")
    print(player1.name)
    print(player1.gender)
    print(player1.charClass)
    player1.attack("Fireball")
    print("\nPress Enter to exit...")
    # Waits for the enter key to exit into the main
    # game loop
    key = readchar.readkey()
    if key == readchar.key.ENTER:
        print("Returning...")

# main game loop
running = True
startScreen = True
player1 = Player("RedHeroX", 100, "Human", "Male")
while running:
    option = menu_option()
    if option == 1:
        start_game()
    elif option == 2:
        display_character_info()
    elif option == 3:
        print("Quitting...")
        running = False
