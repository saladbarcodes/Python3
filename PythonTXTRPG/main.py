from characters import create_character
from game import start_game
from extra_funcs import wait_for_enter_key
from extra_funcs import display_title
from extra_funcs import display_menu
from extra_funcs import get_menu_input

# Menu list
menu = [
    "Start Game",
    "Character Creation",
    "Character Info",
    "Exit"
]
MENUITEMS = len(menu)

# Display Menu
def menu_option():
    display_title()
    display_menu(menu, MENUITEMS)
    return get_menu_input(MENUITEMS)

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