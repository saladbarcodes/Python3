from characters import Enemy
from extra_funcs import display_menu
from extra_funcs import get_menu_input
from combat import battle_encounter 

# start of game logic
def start_game(player1):
    print("We starting BOIS!!")
    print("Welcome " + player1.name + "!\n")
    # Start a pseudo battle
    battle_encounter(player1)
