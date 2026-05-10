import time
import random


import content.story as Story
from content.utility import *
from content.dictionaries import *
from content.item import *
from content.classes import *
from content.gameplay import *
from content.combat_enemy import *

def useless_room(room_name):
    slow_print(f"You can not go to/do anything in {room_name}")
    slow_print("*tip: some classes can do things in certain rooms that other classes can not*")
    press_enter()

def risky_room(room_name):
    slow_print(f"You have entered {room_name}")
    slow_print("which is a risky room")
    slow_print("do you want to proceed?")
    print()
    while True:
        proceed_risky = slow_input("(yes/no): ").lower()

        if proceed_risky == "yes":
            return True
        elif proceed_risky == "no":
            return False
        else:
            slow_print("Invalid input")



def security_wing():
    
    slow_print("you enter security wing")
    slow_print("you see 2 guards and a drone")
    slow_print("what do you want to do?")
    print()
    while len(GameSettings["defeated_enemy"]) != 0:        

        left_option = []
        left_enemy = []        
        for i in range(1,len(GameSettings["Not_Defeated_enemy"])+1):
            left_option.append(f"{GameSettings["Not_Defeated_enemy"][i]["id"]}")
            left_enemy.append(f"{GameSettings["Not_Defeated_enemy"][i]["name"]}")

        slow_print("defeat all the enemy left")
        fight1 = Choiceshandler(left_enemy, "which enemy do you want to fight: ", left_option)

        
        Current_enemy = GameSettings["Not_Defeated_enemy"][int(fight1)]
        result = fight_enemy(player, Current_enemy)

        if result == "win":
            slow_print(f"you killed {Current_enemy["name"]}")
            slow_print("You found a keycard!")
            player["inventory"].append("keycard")

        elif result == "dead":
                GameSettings["OnGoing"] = False
                return "dead"
       
    if len(GameSettings["defeated_enemy"]) == 3:
        slow_print("All enemies defeated. The area is clear.")
        return "next_room"

