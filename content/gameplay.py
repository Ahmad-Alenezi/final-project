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
    if player["class"] == "combat":
        return combat_security_wing()
    if player["class"] == "stealth":
        return stealth_security_wing()
    if player["class"] == "netrunner":
        return netrunner_security_wing()

def combat_security_wing():
    if player["class"] == "combat":
        slow_print("you enter security wing")
        slow_print("you see 2 guards and a drone")
        slow_print("what do you want to do?")
        print()
        while True:
            if len(GameSettings["defeated_enemy"]) == 3:
                slow_print("All enemies defeated. The area is clear.")
                return "next_room"
            
            slow_print("1-attack")
            slow_print("2-view inventory")
            choice3 = slow_input("option 1 or 2: ")

            if choice3 == "1":
                slow_print("which enemy do you want to fight")
                slow_print("1-guard 1")
                slow_print("2-guard 2")
                slow_print("3-drone")
                print()
                fight1 = slow_input("pick your fight: ").lower()
                if fight1 == "1":
                    if "guard1" in GameSettings["defeated_enemy"]:
                        slow_print("guard 1 is already defeated")
                    else:
                        guard1 = create_guard1()
                        result = fight_enemy(player, guard1)

                        if result == "win":
                            GameSettings["defeated_enemy"].append("guard1")
                            slow_print("You found a keycard!")
                            player["inventory"].append("keycard")

                        elif result == "dead":
                            return "dead"
                elif fight1 == "2":
                    if "guard2" in GameSettings["defeated_enemy"]:
                        slow_print("guard 2 is already defeated")
                    else:
                        guard2 = create_guard2()
                        result = fight_enemy(player, guard2)

                        if result == "win":
                            GameSettings["defeated_enemy"].append("guard2")
                            slow_print("You found a medkit!")
                            player["inventory"].append("medkit")

                        elif result == "dead":
                            return "dead"
                elif fight1 == "3":
                    if "drone" in GameSettings["defeated_enemy"]:
                        slow_print("drone is already defeated")
                    else:
                        drone = create_drone()
                        result = fight_enemy(player, drone)

                        if result == "win":
                            GameSettings["defeated_enemy"].append("drone")

                        elif result == "dead":
                            return "dead"
            elif choice3 == "2":
                view_inventory()
            else:
                slow_print("invalid input")


def stealth_security_wing():
       if player["class"] == "stealth":
        slow_print("you enter security wing")
        slow_print("you see 2 guards and a drone")
        slow_print("what do you want to do?")
        print()
        while True:
            if len(GameSettings["defeated_enemy"]) == 3:
                slow_print("All enemies defeated. The area is clear.")
                return "next_room"
            
            slow_print("1-attack")
            slow_print("2-view inventory")
            choice3 = slow_input("option 1 or 2: ")

            if choice3 == "1":
                slow_print("which enemy do you want to fight")
                slow_print("1-guard 1")
                slow_print("2-guard 2")
                slow_print("3-drone")
                print()
                fight1 = slow_input("pick your fight: ").lower()
                if fight1 == "1":
                    if "guard1" in GameSettings["defeated_enemy"]:
                        slow_print("guard 1 is already defeated")
                    else:
                        guard1 = create_guard1()
                        result = fight_enemy(player, guard1)

                        if result == "win":
                            GameSettings["defeated_enemy"].append("guard1")
                            slow_print("You found a keycard!")
                            player["inventory"].append("keycard")

                        elif result == "dead":
                            return "dead"
                elif fight1 == "2":
                    guard2 = create_guard2()
                    result = fight_enemy(player, guard2)

                    if result == "win":
                        GameSettings["defeated_enemy"].append("guard2")
                        slow_print("You found a medkit!")
                        player["inventory"].append("medkit")

                    elif result == "dead":
                        return "dead"
                elif fight1 == "3":
                    drone = create_drone()
                    result = fight_enemy(player, drone)

                    if result == "win":
                        GameSettings["defeated_enemy"].append("drone")

                    elif result == "dead":
                        return "dead"
            elif choice3 == "2":
                view_inventory()
            else:
                slow_print("invalid input")


def netrunner_security_wing():
       if player["class"] == "netrunner":
        slow_print("you enter security wing")
        slow_print("you see 2 guards and a drone")
        slow_print("what do you want to do?")
        print()
        while True:
            if len(GameSettings["defeated_enemy"]) == 3:
                slow_print("All enemies defeated. The area is clear.")
                return "next_room"
            
            slow_print("1-attack")
            slow_print("2-view inventory")
            choice3 = slow_input("option 1 or 2: ")

            if choice3 == "1":
                slow_print("which enemy do you want to fight")
                slow_print("1-guard 1")
                slow_print("2-guard 2")
                slow_print("3-drone")
                print()
                fight1 = slow_input("pick your fight: ").lower()
                if fight1 == "1":
                    if "guard1" in GameSettings["defeated_enemy"]:
                        slow_print("guard 1 is already defeated")
                    else:
                        guard1 = create_guard1()
                        result = fight_enemy(player, guard1)

                        if result == "win":
                            GameSettings["defeated_enemy"].append("guard1")
                            slow_print("You found a keycard!")
                            player["inventory"].append("keycard")

                        elif result == "dead":
                            return "dead"
                elif fight1 == "2":
                    guard2 = create_guard2()
                    result = fight_enemy(player, guard2)

                    if result == "win":
                        GameSettings["defeated_enemy"].append("guard2")
                        slow_print("You found a medkit!")
                        player["inventory"].append("medkit")

                    elif result == "dead":
                        return "dead"
                elif fight1 == "3":
                    drone = create_drone()
                    result = fight_enemy(player, drone)

                    if result == "win":
                        GameSettings["defeated_enemy"].append("drone")

                    elif result == "dead":
                        return "dead"
            elif choice3 == "2":
                view_inventory()
            else:
                slow_print("invalid input")

