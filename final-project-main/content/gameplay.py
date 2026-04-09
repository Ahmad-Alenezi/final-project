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

def combat_security_wing():
    if player["class"] == "combat":
        slow_print("you enter security wing")
        slow_print("you see 2 guards and a drone")
        slow_print("what do you want to do?")
        print()
        while True:
            if len(StoryPrograss["defeated_enemy"]) == 3:
                slow_print("All enemies defeated. The area is clear.")
                break
            
            slow_print("1-attack")
            slow_print("2-view inventory")
            choice3 = input("option 1 or 2: ")

            if choice3 == "1":
                slow_print("which enemy do you want to fight")
                slow_print("1-guard 1")
                slow_print("2-guard 2")
                slow_print("3-drone")
                print()
                fight1 = input("pick your fight: ").lower()
                if fight1 == "1":
                    if "guard1" in StoryPrograss["defeated_enemy"]:
                        slow_print("guard 1 is already defeated")
                    else:
                        guard1 = create_guard1()
                        fight_enemy(player, guard1)
                        if guard1["health"] <= 0:
                            StoryPrograss["defeated_enemy"].append("guard1")
                elif fight1 == "2":
                    if "guard2" in StoryPrograss["defeated_enemy"]:
                        slow_print("guard 2 is already defeated")
                    else:
                        guard2 = create_guard2()
                        fight_enemy(player, guard2)
                        if guard2["health"] <= 0:
                            StoryPrograss["defeated_enemy"].append("guard2")
                elif fight1 == "3":
                    if "drone" in StoryPrograss["defeated_enemy"]:
                        slow_print("drone is already defeated")
                    else:
                        drone = create_drone()
                        fight_enemy(player, drone)
                        if drone["health"] <= 0:
                            StoryPrograss["defeated_enemy"].append("drone")
            elif choice3 == "2":
                view_inventory()
            else:
                slow_print("invalid input")
