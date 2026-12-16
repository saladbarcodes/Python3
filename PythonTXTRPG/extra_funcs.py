import readchar

# Title Settings
TITLEWIDTH = 30
TITLETEXT = "Quzo"
TITLEBORDER = "=" * TITLEWIDTH

# Menu Settings
MENUWIDTH = 30
MENUCHARHOR = "-"
MENUCHARVER = "|"
MENUBORDER = MENUCHARHOR * MENUWIDTH

# Displaying Title and Menu
def display_title():
    print("\n")
    print(TITLEBORDER)
    print(TITLETEXT.center(TITLEWIDTH))
    print(TITLEBORDER, "\n")
def display_menu(MENU, items):
    print(MENUBORDER)
    for i in range(items):
        print(f"{MENUCHARVER} {i+1}. {MENU[i].ljust(MENUWIDTH - 7)} {MENUCHARVER}")
    print(MENUBORDER, "\n")

def wait_for_enter_key():
    print("\nPress Enter to exit...")
    key = readchar.readkey()
    while not key == readchar.key.ENTER:
        key = readchar.readkey()
        pass

def get_menu_input(items):
    checking = True
    # Just makes sure that the user input cannot be invalid
    # This includes strings and numbers out of range
    while checking:
        try:
            option = int(input(f"Select an option (1-{items}) "))
            if option <= items and option > 0:
                checking = False
            else:
                print("Option out of range!")
        except ValueError:
            print("Invalid input!")
    return option