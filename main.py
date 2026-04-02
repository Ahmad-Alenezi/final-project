import time
import random

# player dictionary (keep at top)
player = {
    "name": "",
    "class": "",
    "health": 0,
    "power": 0,
    "inventory": [],
    "has_chip": False,
    "has_implant_weapon": False,
    "can_hack": False,
    "can_stealth": False
}

# enemies dictionary 
guard1 = {
    "name": "Guard 1",
    "health": 80,
    "power": random.randint(10,15),
    "has_keycard": True,
    "has_uniform": False
}

guard2 = {
    "name": "Guard 2",
    "health": 80,
    "power": random.randint(10,15),
    "has_keycard": False,
    "has_uniform": True
}

drone = {
    "name": "Drone",
    "health": 50,
    "power": random.randint(15,20)
}

# instead of the text being spammed as a whole it pastes letter by letter by using a function called slow_print
def slow_print(text, new_line=True):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.1)     #change the value to from 0.1 0.0 for quick test
    
    if new_line:
        print()

# same thing for input but using a function called slow_input
def slow_input(prompt):
    slow_print(prompt, new_line=False)
    return input()

# makes sure user only presses enter
def press_enter():
    while True:
        user_input = slow_input("Press Enter to continue...")
        
        if user_input == "":
            break
        else:
            slow_print("Invalid input")

player["name"] = slow_input("enter your name: ")

slow_print("Project: Zero Day")
press_enter()

#intro for the story
slow_print("Darkness.")
slow_print("A sharp ringing fills your ears.")
slow_print("...beep... beep... beep...")
slow_print("Your eyes slowly open.")
slow_print("You are lying on a cold metal table.")
slow_print("The air smells sterile and artificial.")
slow_print("Dim red lights flicker above you, casting shadows across the room.")
slow_print("For a moment, you cannot remember anything.")
slow_print("Who you are.")
slow_print("Why you are here.")
slow_print("Then")
slow_print("AI: WARNING Subject instability detected.")
slow_print("A mechanical voice echoes through the chamber.")
slow_print("AI: Initiating lockdown protocol.")
slow_print("The room suddenly hums to life.")
slow_print("Alarms begin to blare.")
slow_print("Red lights flash faster.")
slow_print("You sit up, your head pounding.")
slow_print("Your body feels weak but functional.")
slow_print("You look around.")
slow_print("This is not a hospital.")
slow_print("This is a containment unit.")
slow_print("The door in front of you unlocks with a sharp hiss.")
slow_print("AI: All subjects are to remain in place.")
slow_print("The voice pauses.")
slow_print("Then colder this time")
slow_print("AI: Non compliance will result in termination.")
slow_print("Silence.")
slow_print("You have one chance.")
slow_print("Escape.")

press_enter()

# going to hallway
slow_print("You swing your legs off the table and stand.")
slow_print("Your body feels heavy, but you force yourself forward.")
slow_print("The metal floor is cold beneath your feet.")
slow_print("The alarms continue to echo through the chamber.")
slow_print("You look toward the door.")
slow_print("It is already open.")
slow_print("A faint red glow spills in from outside.")
slow_print("You hesitate for a moment.")
slow_print("Then you step forward.")
slow_print("Out of the chamber.")
slow_print("Into the unknown.")
slow_print("")
slow_print("You enter a long hallway.")
slow_print("The walls are lined with cables and flickering lights.")
slow_print("Sparks burst from a damaged panel nearby.")
slow_print("The air feels tense, like the entire facility is about to collapse.")
slow_print("The alarm is louder here.")
slow_print("More aggressive.")
slow_print("")
slow_print("Something is very wrong.")

press_enter()

# talking to viktor the ripperdoctor and scientist
slow_print("You hear something.")
slow_print("A faint movement nearby.")
slow_print("You turn your head slowly.")
slow_print("There is someone there.")
slow_print("A man, crouched behind a broken console.")
slow_print("He looks injured.")
slow_print("But his eyes are sharp.")
slow_print("Watching you.")
slow_print("")
slow_print("AI: WARNING Unauthorized movement detected.")
slow_print("All subjects are to remain in place.")
slow_print("")
slow_print("The man raises his hand slightly.")
slow_print("Not threatening.")
slow_print("A signal.")
slow_print("")
slow_print("Viktor: Keep your voice down.")
slow_print("Viktor: They are listening.")

press_enter()

slow_print("you hesitate")
slow_print("you do not know if you can trust him")
slow_print("time is running out")
print()

slow_print("1-Talk to Viktor")
slow_print("2-ignore Viktor")

while True:
    choice1 = slow_input("your choice: ")
    if choice1 == "1" or choice1 == "2":
        break
    else:
        slow_print("you can only choose 1 or 2")

if choice1 == "1":
    slow_print(f"{player['name']}: who are you?")
    slow_print("Viktor: m-my name is Viktor")
    slow_print("Viktor: I am a scientist and a ripperdoc at Arasaka")
    slow_print("Viktor: I have been trying to leave Arasaka for so long")
    slow_print("Viktor: but they will not let me")
    slow_print("Viktor: please take this data chip and expose them")
    print()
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

# some items
    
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



# class selection
slow_print("select a class")
slow_print("1-combat")
slow_print("2-stealth")
slow_print("3-netrunner")

while True:
    class_choice = slow_input("select a class: ")
    if class_choice == "1":
        slow_print("You picked Combat.")
        slow_print("You rely on raw strength and direct confrontation.")
        slow_print("This path focuses on fighting enemies head on and surviving through force.")
        slow_print("Weapons and medkits will be especially useful to you.")
        player["class"] = "combat"
        slow_print("You feel a surge of power through your arm.")
        slow_print("A hidden mechanism activates beneath your skin.")
        slow_print("A built in weapon deploys from your arm.")
        slow_print("You are now equipped for direct combat.")
        break
    elif class_choice == "2":
        slow_print("You picked Stealth.")
        slow_print("You survive by staying unseen and thinking carefully.")
        slow_print("This path focuses on avoiding detection, bypassing threats, and using disguise.")
        slow_print("A single mistake can expose you, but careful choices make escape much easier.")
        player["class"] = "stealth"
        break
    elif class_choice == "3":
        slow_print("You picked Netrunner.")
        slow_print("You rely on hacking, system control, and sharp thinking.")
        slow_print("This path focuses on terminals, locked systems, and digital access.")
        slow_print("If you use the facility systems correctly, you may escape without direct combat.")
        player["class"] = "netrunner"
        break
    else:
        slow_print("invalid input")
        
# a function for each class             hard part >:(

def combat(): 

    player["health"] = 120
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
    player["power"] = random.randint(0,5)
    player["has_implant_weapon"] = False
    player["can_hack"] = True
    player["can_stealth"] = False
    player["inventory"].append("hacking chip")

    slow_print("You picked Netrunner.")
    slow_print("You rely on intelligence, hacking, and system control.")
    slow_print("This path focuses on terminals, locked systems, and digital access.")
    slow_print("If used correctly, the facility itself can become your greatest weapon.")

if player["class"] == "combat":
    combat()
elif player["class"] == "stealth":
    stealth()
elif player["class"] == "netrunner":
    netrunner()

# i will reuse this a lot so i made a function to view inventory (still needs some fixing with items)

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
    else:
        enemy["stunned"] = True
        slow_print(f"{enemy['name']} is disrupted and stunned!")

    player["inventory"].remove("hacking chip")

def medkit():
    player["health"] += 30
    slow_print("You used a medkit.")
    slow_print(f"Your health is now {player['health']}")
    player["inventory"].remove("medkit")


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
        slow_print("type the item name to use it")
        slow_print("type (back) to leave")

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
                slow_print("Your implant weapon is always active.")
                slow_print("It adds 10 damage to every attack")
            elif item_choice == "flash bomb" and "flash bomb" in player["inventory"]:
                slow_print("A flash bomb stuns enemies")
                slow_print("You can't use that right now.")
            elif item_choice == "hacking chip" and "hacking chip" in player["inventory"]:
                slow_print("explodes drones and stuns guards")
                slow_print("You can't use that right now.")
            else:
                slow_print("Invalid choice.")

        else:
            if item_choice == "medkit" and "medkit" in player["inventory"]:
                medkit()
                break
            elif item_choice == "data chip" and "data chip" in player["inventory"]:
                data_chip()
            elif item_choice == "implant weapon" and "implant weapon" in player["inventory"]:
                slow_print("Your implant weapon is always active.")
            elif item_choice == "flash bomb" and "flash bomb" in player["inventory"]:
                use_flash_bomb(player, enemy)
                break
            elif item_choice == "hacking chip" and "hacking chip" in player["inventory"]:
                use_hacking_chip(player, enemy)
                break
            else:
                slow_print("Invalid choice.")


# going to next room

slow_print("hallway splits into 3 directions")
slow_print("each looks different")
slow_print("you do not fully know what is inside")
print()

if player["class"] == "netrunner":
    slow_print("...static...")
    slow_print("...connection established...")
    print()

    slow_print("Unknown Voice: Can you hear me?")
    slow_print("Unknown Voice: Do not panic.")
    slow_print("Unknown Voice: I am not part of the facility.")
    print()

    slow_print(f"{player['name']}: who is this")
    print()

    slow_print("Lucy: My name is Lucy.")
    slow_print("Lucy: I have been inside their systems for a long time.")
    slow_print("Lucy: I saw what they did to you.")
    print()

    slow_print("Lucy: You do not have much time.")
    slow_print("Lucy: Security is collapsing, but it will not stay that way.")
    print()

    slow_print("Lucy: In front of you are three paths.")
    slow_print("Lucy: Each one leads somewhere different.")
    print()

    slow_print("Lucy: The Server Room is full of terminals.")
    slow_print("Lucy: I can guide you through it if you can access the systems.")
    print()

    slow_print("Lucy: The Security Wing is dangerous.")
    slow_print("Lucy: Guards and drones are still active there.")
    print()

    slow_print("Lucy: The ventilation system is narrow and unstable.")
    slow_print("Lucy: But it might allow you to move without being seen.")
    print()

    slow_print("Lucy: Choose carefully.")
    slow_print("Lucy: I will be watching.")
    print()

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
        "hacked": False
    }

def fight_enemy(player, enemy):
    while player["health"] > 0 and enemy["health"] > 0:
        slow_print("what do you want to do?")
        slow_print("1-attack")
        slow_print("2-view inventory")
        print()
        choice = slow_input("your choice (1/2): ")
        if choice == "1":
            enemy["health"] -= player["power"]
            slow_print(f"you deal {player['power']} to {enemy['name']}")
            slow_print(f"your health: {player['health']}")
            slow_print(f"enemy health: {enemy['health']}")
            if enemy["health"] <= 0:
                slow_print(f"{enemy['name']} has been defeated")
                print()
                break
            elif enemy["health"] > 0:
                player["health"] -= enemy["power"]
                slow_print(f"enemy has dealt {enemy['power']} to you")
                slow_print(f"your health: {player['health']}")
                slow_print(f"enemy health: {enemy['health']}")
                if player["health"] <= 0:
                    slow_print("YOU DIED")
                    slow_print("ending #2: Containment Successful")
                    break
        elif choice == "2": 
            view_inventory()
    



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

    elif player["class"] == "netrunner" and options2 == "1":
        slow_print("You go inside the server room")
        slow_print("")


def combat_path():
    slow_print("You move toward the Security Wing.")
    slow_print("The hallway narrows.")
    slow_print("Sparks burst from overhead panels.")
    slow_print("You can hear heavy footsteps and the hum of a drone somewhere ahead.")
    press_enter()

    enemies_defeated = {
        "gurad 1": False,
        "gurad 2": False,
    }
    while not all(enemies_defeated.values()):
        slow_print("Security Wing, chose your target: ")
        print()

        if not enemies_defeated["gurad 1"]:
            slow_print("1- gurad 1 has keycard ")
        else:
            slow_print("1- gurad 1 defeated ")
        if not enemies_defeated["gurad 2"]:
            slow_print('2- gurad 2 has medkit ')
        else:
            slow_print('2 - gurad 2 defeated ')
        slow_print('3 - view inventory ')
        print()

        wing_choice = slow_input(" your choice")
        
        # Gurad 1
        if wing_choice == '1':
            if enemies_defeated["gurad 1"]:
                slow_print('guard 1 is dead')
                press_enter
                continue
            slow_print('guard 1 steps into the path')
            slow_print('guard 1: Halt. You are not authorized to be here.')
            press_enter

            g1 = create_guard1
            fight_enemy(player, g1)
            if player["health"] <= 0:
                slow_print("Guard 1 collapses.")
                slow_print("You search his body and find a keycard.")
                player["inventory"].append("keycard")
                slow_print("Keycard added to inventory.")
                enemies_defeated["guard1"] = True
                press_enter()

            # Guard 2

            elif wing_choice == '2':
                if enemies_defeated["gurad 2"]:
                    slow_print("Guard 2 is already defeated.")
                    press_enter()
                    continue

            slow_print("Guard 2 is patrolling a side corridor.")
            slow_print("He spots you immediately.")
            slow_print("Guard 2: Another escaped subject. This ends now.")
            press_enter()

            g2 = create_guard2
            fight_enemy(player, g2)

            if player["health"] <= 0:
                return
            slow_print('guard 2 down.')
            slow_print('you notice a medkit clipped to his belt.')
            print()

            while True:
                take_medkit = slow_input('Take the medkit (yes/no): ').lower()
                if take_medkit == "yes":
                    player["inventory"].append("medkit")
                    slow_print('Medkit added to inventory')
                    break
                elif take_medkit == "no":
                    break
                else:
                    slow_print("Invalid input")
            enemies_defeated["gurad 2"] == True
            press_enter

        # Inventory
        elif wing_choice == "3":
            view_inventory()
        else:
            slow_input("Invalid input")
    slow_print("Both guards are down.")
    slow_print("You move deeper into the Security Wing.")

    
