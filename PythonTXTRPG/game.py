from characters import Enemy
from extra_funcs import display_menu
from extra_funcs import get_menu_input

def create_enemy():
    enemy = Enemy()
    enemy.hp = 120
    enemy.enemType = "Slime"
    return enemy    

def battle_encounter(player1):
    print(f"Player: {player1.name}")
    print(f"HP: {player1.hp}")
    print("\n")
    enemy1 = create_enemy()
    print(f"Enemy: {enemy1.enemType}")
    print(f"HP: {enemy1.hp}")
    display_menu(player1.playerOptions, player1.optionsNum)
    option = get_menu_input(player1.optionsNum) - 1
    print(f"{player1.name} decided to {player1.playerOptions[option]}")
    if option == 0:
        enemy1.hp -= 20
    print(f"Player: {player1.name}")
    print(f"HP: {player1.hp}\n")
    print(f"Enemy: {enemy1.enemType}")
    print(f"HP: {enemy1.hp}")

# start of game logic
def start_game(player1):
    print("We starting BOIS!!")
    print("Welcome " + player1.name + "!\n")
    # Start a pseudo battle
    battle_encounter(player1)
