from player import create_character
from game import start_game
from extra_funcs import wait_for_enter_key
# Title Settings
TITLEWIDTH = 30
TITLETEXT = "Quzo"
TITLEBORDER = "=" * TITLEWIDTH
# Menu Settings
menu = [
    "1. Start Game",
    "2. Character Creation",
    "3. Character Info",
    "4. Exit"
]
MENUITEMS = len(menu)
MENUWIDTH = 25
MENUCHARHOR = "-"
MENUCHARVER = "|"
MENUBORDER = MENUCHARHOR * MENUWIDTH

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
            option = int(input(f"Select an option (1-{MENUITEMS}) "))
            if option <= MENUITEMS and option > 0:
                checking = False
            else:
                print("Option out of range!")
        except ValueError:
            print("Invalid input!")
    return option

# main game loop
def main_menu():
    running = True
    startScreen = True
    player1 = None
    while running:
        option = menu_option()
        if option == 1:
            start_game(player1)
        elif option == 2:
            player1 = create_character(player1)
        elif option == 3:
            if player1 == None:
                print("\nNothing to show.")
                print("Use the menu to create a character.")
            else:
                player1.show_char_info()
        elif option == 4:
            print("Quitting...")
            running = False

if __name__ == "__main__":
    main_menu()