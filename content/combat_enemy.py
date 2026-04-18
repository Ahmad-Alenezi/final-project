import random
from content.utility import *
from content.inventory import *

# combat + enemy functions

def create_guard1():
    return {
        "name": "Guard 1",
        "health": 80,
        "power": random.randint(5,10),
        "has_keycard": True,
        "has_uniform": False,
        "stunned": False
    }

def create_guard2():
    return {
        "name": "Guard 2",
        "health": 80,
        "power": random.randint(5,10),
        "has_keycard": False,
        "has_uniform": True,
        "stunned": False
    }

def create_drone():
    return {
        "name": "Drone",
        "health": 50,
        "power": random.randint(10,15),
        "hacked": False,
        "stunned": False
    }

def adam_smasher_scene():
    slow_print("A massive figure steps out of the smoke.")
    slow_print("Adam Smasher.")
    slow_print("You instantly realize this is not a fight you can win.")
    print()
    slow_print("1-Fight Adam Smasher")
    slow_print("2-Avoid him")

    while True:
        choice = slow_input("your choice: ")
        if choice == "1":
            slow_print("You charge at Adam Smasher.")
            slow_print("He crushes you instantly.")
            slow_print("ENDING #2: Containment Successful")
            return "dead"
        elif choice == "2":
            slow_print("You avoid Adam Smasher and slip past him.")
            return "escaped"
        else:
            slow_print("invalid input")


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
                return "win"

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
                        return "dead"
  
        
        elif choice == "2": 
            result = view_inventory(enemy)

            if enemy["health"] <= 0:
                return "win"

            if result == "keep_turn":
                continue
        
        else:
            slow_print("invalid input")



