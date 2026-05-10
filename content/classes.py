import random

from content.utility import *
from content.dictionaries import *
import content.story as Story 
# class function

def combat(): 
    player["class"] = "combat"
    player["health"] = 120
    player["max_health"] = 120
    player["power"] = random.randint(10,30)
    player["has_implant_weapon"] = True
    player["can_hack"] = False
    player["can_stealth"] = False
    player["inventory"].append("implant weapon")

    log(f"user is a {player["class"]} now")

    slow_print("You picked Combat.")
    slow_print("You rely on raw strength and direct confrontation.")
    slow_print("This path focuses on fighting enemies head on and surviving through force.")
    slow_print("Weapons and medkits will be especially useful to you.")

def stealth():
    player["class"] = "stealth"
    player["health"] = 100
    player["max_health"] = 100
    player["power"] = random.randint(5,10)
    player["has_implant_weapon"] = False
    player["can_hack"] = False
    player["can_stealth"] = True
    player["inventory"].append("flash bomb")
    player["inventory"].append("flash bomb")

    log(f"user is a {player["class"]} now")

    slow_print("You picked Stealth.")
    slow_print("You rely on patience, precision, and staying unseen.")
    slow_print("This path focuses on avoiding detection, bypassing threats, and using disguise.")
    slow_print("Careful movement and timing will be the key to your survival.")

def netrunner():
    player["class"] = "netrunner"
    player["health"] = 80
    player["max_health"] = 80
    player["power"] = random.randint(0,5)
    player["has_implant_weapon"] = False
    player["can_hack"] = True
    player["can_stealth"] = False
    player["inventory"].append("hacking chip")

    log(f"user is a {player["class"]} now")

    slow_print("You picked Netrunner.")
    slow_print("You rely on intelligence, hacking, and system control.")
    slow_print("This path focuses on terminals, locked systems, and digital access.")
    slow_print("If used correctly, the facility itself can become your greatest weapon.")
    slow_print_mlti(Story.story[5]["content"])
