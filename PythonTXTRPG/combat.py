import random

from extra_funcs import display_menu
from extra_funcs import get_menu_input
from characters import create_enemy

# Plan is to simulate one entire battle

def current_battle_state(player1, enemy1):
    print(f"Player: {player1.name}")
    print(f"HP: {player1.hp}")
    print("\n")
    print(f"Enemy: {enemy1.enemType}")
    print(f"HP: {enemy1.hp}")

def player_turn(player1, enemy1):
    option = get_menu_input(player1.optionsNum) - 1
    print(f"{player1.name} decided to {player1.playerOptions[option]}")
    if option == 0:
        enemy1.hp -= 20
    elif option == 2:
        return False
    return True
def enemy_turn(enemy1, player1):
    enemRandOption = random.randint(1, 2)
    if enemRandOption == 1:
        player1.hp -= 10
    elif enemRandOption == 2:
        print("Slime blocked!")

def battle_encounter(player1):
    enemy1 = create_enemy()
    battleState = True
    if enemy1.isShiny == True:
        print(f"You encountered a shiny {enemy1.enemType}")
    else:
        print(f"You encountered a {enemy1.enemType}")
    while player1.hp >= 1 and enemy1.hp >= 1 and battleState == True:
        current_battle_state(player1, enemy1)
        display_menu(player1.playerOptions, player1.optionsNum)
        battleState = player_turn(player1, enemy1)
        enemy_turn(enemy1, player1)

    print("Battle has concluded...")