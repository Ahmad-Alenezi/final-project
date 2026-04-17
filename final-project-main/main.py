import time
import random


import content.story as Story
from content.utility import *
from content.dictionaries import *
from content.item import *
from content.classes import *
from content.gameplay import *
from content.combat_enemy import *

# main game flow

player["name"] = slow_input("enter your name: ")
Story.StartStory()


while True:
    choice1 = slow_input("your choice: ")
    if choice1 == "1" or choice1 == "2":
        break
    else:
        slow_print("you can only choose 1 or 2")

if choice1 == "1":

    slow_print_mlti(Story.story[4]["content"])

    while True:
        take_chip= slow_input("take data chip (yes/no)?: ").lower()
        if take_chip == "yes":
            slow_print(f"{player['name']}: thank you Viktor I will make sure to expose them")
            player["inventory"].append("data chip")
            player["has_chip"] = True
            break
        elif take_chip == "no":
            slow_print(f"{player['name']}: screw off")
            player["has_chip"] = False
            break
        else:
            slow_print("invalid input try again")
elif choice1 == "2":
    slow_print(f"{player['name']}: *ignoring Viktor and continuing*")


# class selection
slow_print("select a class")
slow_print("1-combat")
slow_print("2-stealth")
slow_print("3-netrunner")

while True:
    class_choice = slow_input("select a class: ")
    if class_choice == "1":
        player["class"] = "combat"
        break

    elif class_choice == "2":
        player["class"] = "stealth"
        break

    elif class_choice == "3":
        player["class"] = "netrunner"
        break

    else:
        slow_print("invalid input")

if player["class"] == "combat":
    combat()
elif player["class"] == "stealth":
    stealth()
elif player["class"] == "netrunner":
    netrunner()

# going to next room

slow_print("hallway splits into 3 directions")
slow_print("each looks different")
slow_print("you do not fully know what is inside")
print()

if player["class"] == "netrunner":
    slow_print_mlti(Story.story[5]["content"])


while True:
    slow_print("1-Server room")
    slow_print("2-Security Wing")
    slow_print("3-Vent")
    slow_print("4-view inventory")  

    options2 = slow_input("pick your option: ")
    if player["class"] == "combat":
        if options2 == "1":
            useless_room("server room")
        elif options2 == "2":
            result = combat_security_wing()

            if result == "dead":
                break
            elif result == "next_room":
                slow_print("you move to the next room")
                break
        elif options2 == "3":
            useless_room("Vent")
        elif options2 == "4":
            view_inventory()

    elif player["class"] == "stealth":
        if options2 == "1":
            useless_room("server room")
        elif options2 == "2":
            result = stealth_security_wing()

            if result == "dead":
                break
            elif result == "next_room":
                slow_print("you move to the next room")
                break
        elif options2 == "3":
            continue
        elif options2 == "4":
            view_inventory()

    elif player["class"] == "netrunner":
        if options2 == "1":
            continue
        elif options2 == "2":
            result = netrunner_security_wing()

            if result == "dead":
                break
            elif result == "next_room":
                slow_print("you move to the next room")
                break
        elif options2 == "3":
            useless_room("vent")
        elif options2 == "4":
            view_inventory()
    