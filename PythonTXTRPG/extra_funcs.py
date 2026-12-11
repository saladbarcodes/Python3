import readchar

def wait_for_enter_key():
    print("\nPress Enter to exit...")
    key = readchar.readkey()
    while not key == readchar.key.ENTER:
        key = readchar.readkey()
        pass