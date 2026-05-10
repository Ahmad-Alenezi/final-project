import random

from content.utility import *
from content.dictionaries import *



# item functions

def data_chip():
    slow_print("ACCESSING DATA CHIP...")
    slow_print("")

    slow_print("LOADING FILES...")
    slow_print("")

    slow_print("LOG ENTRY 01")
    slow_print("Memory reset procedure successful")
    slow_print("Subject awareness reduced")
    slow_print("")

    slow_print("LOG ENTRY 02")
    slow_print("Behavioral instability detected")
    slow_print("Subject showing signs of resistance")
    slow_print("")

    slow_print("LOG ENTRY 03")
    slow_print("Cybernetic augmentation trials ongoing")
    slow_print("Subjects converted for combat purposes")
    slow_print("")

    slow_print("LOG ENTRY 04")
    slow_print("Non compliant subjects are terminated")
    slow_print("Memory wipe required before reuse")
    slow_print("")

    slow_print("LOG ENTRY 05")
    slow_print("Threat containment protocol activated")
    slow_print("Deploy unit Adam Smasher")
    slow_print("")

    slow_print("FINAL NOTE")
    slow_print(f"{player['name']} is the latest test subject")
    slow_print(f"Subject awakening status: impossible")



def use_flash_bomb(player, enemy):
    log("user used flash_bomb")
    slow_print("You throw a flash bomb!")
    slow_print(f"{enemy['name']} is blinded and stunned!")
    enemy["stunned"] = True
    player["inventory"].remove("flash bomb")

def use_hacking_chip(player, enemy):
    log("user add hacking chip")
    slow_print("You activate the hacking chip!")

    if enemy["name"] == "Drone":
        enemy["health"] = 0
        slow_print("The drone sparks violently and explodes!")
        slow_print(f"{enemy['name']} has been defeated")
    else:
        chance1 = random.randint(1,100)
        if chance1 <= 30:
            enemy["stunned"] = True
            slow_print("You override the enemy's systems!")
            slow_print(f"{enemy['name']} is disrupted and stunned!")
        else:
            slow_print(f"The hacking attempt on {enemy['name']} failed!")


def medkit():
    if "medkit" not in player["inventory"]:
        slow_print("You do not have a medkit")
        return
    log("user used medkit")
    player["health"] += 30
    if player["health"] > player["max_health"]:
        player["health"] = player["max_health"]
    slow_print("You used a medkit.")
    slow_print(f"Your health is now {player['health']}")
    player["inventory"].remove("medkit")

