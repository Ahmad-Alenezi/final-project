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

Story.StartStory() # ask for user name inside

choice1= Choiceshandler(["Talk to Viktor","ignore Viktor"],"your choice :",["1","2"])
if choice1 == "1":
    slow_print_mlti(Story.story[4]["content"])
 
    take_chip = Choiceshandler([],"take data chip (yes/no)?: ",["yes","no"])
    if take_chip == "yes":
        slow_print(f"{player['name']}: thank you Viktor I will make sure to expose them")
        player["inventory"].append("data chip")
        player["has_chip"] = True
    
    elif take_chip == "no":
        slow_print(f"{player['name']}: screw off")
        player["has_chip"] = False
            
elif choice1 == "2":
    slow_print(f"{player['name']}: *ignoring Viktor and continuing*")


# class selection
class_choice = Choiceshandler(["combat", "stealth","netrunner"],"select a class: ",["1","2","3"])
if class_choice == "1":
    player["class"] = "combat"
elif class_choice == "2":
    player["class"] = "stealth"
elif class_choice == "3":
    player["class"] = "netrunner"
        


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


while True:
    options2 = Choiceshandler(["Server room","Security Wing","Vent","view inventory"], "pick your option: ", ["1","2","3","4"])

    if options2 == "1":
        if player["class"] == "combat" or player["class"] == "stealth":
            useless_room("server room")
        else:
            continue

    elif options2 == "2":
        result = security_wing() # it handel all classes without having to write each case
        if result == "dead":
            break
        elif result == "next_room":
            slow_print("you move to the next room")
            break


    elif options2 == "3":
        if player["class"] == "combat" or player["class"] == "netrunner":
            useless_room("Vent")
        else:
            continue

    elif options2 == "4":
        view_inventory()