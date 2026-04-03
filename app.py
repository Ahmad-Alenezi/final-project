# imports
import time
import random


import content.story as Story
from engine.utility import *
from engine.dictionaries import *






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

slow_print("you need to move")
slow_print("*you have three paths to choose from*")
slow_print("*you must choose how to proceed*")
print()


def use_flash_bomb(player, enemy):

    slow_print("You throw a flash bomb!")
    slow_print(f"{enemy['name']} is blinded and stunned!")
    enemy["stunned"] = True
    player["inventory"].remove("flash bomb")

def use_hacking_chip(player, enemy):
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
    player["health"] += 30
    if player["health"] > player["max_health"]:
        player["health"] = player["max_health"]
    slow_print("You used a medkit.")
    slow_print(f"Your health is now {player['health']}")
    player["inventory"].remove("medkit")





# inventory function

def view_inventory(enemy=None):
    while True:
        slow_print("Inventory:")

        if len(player["inventory"]) == 0:
            slow_print("Your inventory is empty.")
            press_enter()
            break

        for item in player["inventory"]:
            slow_print(f"- {item}")

        print()
        slow_print("Type an item name to inspect or use it.")
        slow_print("Type (back) to leave.")


        item_choice = slow_input("your choice: ").lower()

        if item_choice == "back":
            break

        if enemy is None:
            if item_choice == "medkit" and "medkit" in player["inventory"]:
                medkit()
                break
            elif item_choice == "data chip" and "data chip" in player["inventory"]:
                data_chip()
            elif item_choice == "implant weapon" and "implant weapon" in player["inventory"]:
                slow_print("Your implant weapon is built in and may activate during attacks.")
                slow_print("It has a chance to deal 20 extra damage.")
            elif item_choice == "flash bomb" and "flash bomb" in player["inventory"]:
                slow_print("A flash bomb blinds and stuns an enemy.")
                slow_print("You can only use it during battle.")

            elif item_choice == "hacking chip" and "hacking chip" in player["inventory"]:
                slow_print("The hacking chip can destroy drones and may stun guards.")
                slow_print("You can only use it during battle.")

            else:
                slow_print("Invalid choice.")

        else:
            if item_choice == "medkit" and "medkit" in player["inventory"]:
                medkit()
                break

            elif item_choice == "data chip" and "data chip" in player["inventory"]:
                data_chip()

            elif item_choice == "implant weapon" and "implant weapon" in player["inventory"]:
                slow_print("Your implant weapon is built in and may activate during attacks.")
                slow_print("It has a chance to deal 20 extra damage.")

            elif item_choice == "flash bomb" and "flash bomb" in player["inventory"]:
                use_flash_bomb(player, enemy)
                slow_print("You can still attack this turn.")
                return "keep_turn"

            elif item_choice == "hacking chip" and "hacking chip" in player["inventory"]:
                use_hacking_chip(player, enemy)
                slow_print("You can still attack this turn.")
                return "keep_turn"

            else:
                slow_print("Invalid choice.")





# combat + enemy functions

def create_guard1():
    return {
        "name": "Guard 1",
        "health": 80,
        "power": random.randint(10,15),
        "has_keycard": True,
        "has_uniform": False,
        "stunned": False
    }

def create_guard2():
    return {
        "name": "Guard 2",
        "health": 80,
        "power": random.randint(10,15),
        "has_keycard": False,
        "has_uniform": True,
        "stunned": False
    }

def create_drone():
    return {
        "name": "Drone",
        "health": 50,
        "power": random.randint(15,20),
        "hacked": False,
        "stunned": False
    }

def fight_enemy(player, enemy):
    while player["health"] > 0 and enemy["health"] > 0:
        slow_print("what do you want to do?")
        slow_print("1-attack")
        slow_print("2-view inventory")
        print()
        choice = slow_input("your choice (1/2): ")
       
        if choice == "1":
            damage = player["power"]
            if "implant weapon" in player["inventory"]:
                chance = random.randint(1,100)
                if chance <= 30:             # 30% chance activation
                    damage += 20
                    slow_print("Your implant weapon activates!")
                    slow_print("CRITICAL STRIKE!")

            enemy["health"] -= damage
            slow_print(f"you attack!")
            slow_print(f"you deal {damage} to {enemy['name']}")
            slow_print(f"your health: {player['health']}")
            slow_print(f"enemy health: {enemy['health']}")

            if enemy["health"] <= 0:
                slow_print(f"{enemy['name']} has been defeated")
                print()
                break

            elif enemy["health"] > 0:
                if enemy["stunned"]:
                    slow_print(f"{enemy['name']} is stunned and cannot move!")
                    enemy["stunned"] = False
                else:
                    player["health"] -= enemy["power"]
                    slow_print(f"enemy has dealt {enemy['power']} to you")
                    slow_print(f"your health: {player['health']}")
                    slow_print(f"enemy health: {enemy['health']}")

                    if player["health"] <= 0:
                        slow_print("YOU DIED")
                        slow_print("ending #2: Containment Successful")
                        break
  
        
        elif choice == "2": 
            result = view_inventory(enemy)

            if enemy["health"] <= 0:
                break

            if result == "keep_turn":
                continue
        
        else:
            slow_print("invalid input")





# class function

def combat(): 

    player["health"] = 120
    player["max_health"] = 120
    player["power"] = random.randint(10,30)
    player["has_implant_weapon"] = True
    player["can_hack"] = False
    player["can_stealth"] = False
    player["inventory"].append("implant weapon")

    slow_print("You picked Combat.")
    slow_print("You rely on raw strength and direct confrontation.")
    slow_print("This path focuses on fighting enemies head on and surviving through force.")
    slow_print("Weapons and medkits will be especially useful to you.")

def stealth():

    player["health"] = 100
    player["max_health"] = 100
    player["power"] = random.randint(5,10)
    player["has_implant_weapon"] = False
    player["can_hack"] = False
    player["can_stealth"] = True
    player["inventory"].append("flash bomb")
    player["inventory"].append("flash bomb")

    slow_print("You picked Stealth.")
    slow_print("You rely on patience, precision, and staying unseen.")
    slow_print("This path focuses on avoiding detection, bypassing threats, and using disguise.")
    slow_print("Careful movement and timing will be the key to your survival.")

def netrunner():

    player["health"] = 80
    player["max_health"] = 80
    player["power"] = random.randint(0,5)
    player["has_implant_weapon"] = False
    player["can_hack"] = True
    player["can_stealth"] = False
    player["inventory"].append("hacking chip")

    slow_print("You picked Netrunner.")
    slow_print("You rely on intelligence, hacking, and system control.")
    slow_print("This path focuses on terminals, locked systems, and digital access.")
    slow_print("If used correctly, the facility itself can become your greatest weapon.")






# room + helper functions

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

    slow_print_mlti(Story.TalkingToViktor_Choice_1)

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
    slow_print_mlti(Story.ChosingNetrunner)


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
            continue
        elif options2 == "3":
            useless_room("Vent")
        elif options2 == "4":
            view_inventory()

    elif player["class"] == "stealth":
        if options2 == "1":
            useless_room("server room")
        elif options2 == "2":
            continue
        elif options2 == "3":
            continue
        elif options2 == "4":
            view_inventory()

    elif player["class"] == "netrunner":
        if options2 == "1":
            continue
        elif options2 == "2":
            continue
        elif options2 == "3":
            useless_room("vent")
        elif options2 == "4":
            view_inventory()
    