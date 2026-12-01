import readchar

def menu_option():
    print("RPG Game Name Pending!\n")
    print("1. Start Game")
    print("2. Character Info")
    print("3. Exit\n")
    checking = True
    # Just makes sure that the user input cannot be invalid
    # This includes strings and numbers out of range
    while checking:
        try:
            option = int(input("Select an option (1-3) "))
            if option < 3 and option > 0:
                checking = False
            else:
                print("Option out of range!")
        except ValueError:
            print("Invalid input!")
    return option

def start_game():
    print("\nStarting game...\n")

def display_character_info():
    print("Character Information")
    print("Press Enter to exit...")
    # Waits for the enter key to exit into the main
    # game loop
    key = readchar.readkey()
    if key == readchar.key.ENTER:
        print("Character Sheet")
    print(key)

# main game loop
running = True
startScreen = True
while running:
    option = menu_option()
    if option == 1:
        start_game()
    elif option == 2:
        display_character_info()
    elif option == 3:
        print("Quitting...")
        running = False
