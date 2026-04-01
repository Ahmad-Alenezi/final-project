import time
import random
inventory = []

# instead of the text being spammed as a whole it pastes letter by letter by using a function called slow_print
def slow_print(text, new_line=True):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.0)     #change the value to from 0.1 0.0 for quick test
    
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

name = slow_input("enter your name: ")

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
    slow_print(f"{name}: who are you?")
    slow_print("Viktor: m-my name is Viktor")
    slow_print("Viktor: I am a scientist and a ripperdoc at Arasaka")
    slow_print("Viktor: I have been trying to leave Arasaka for so long")
    slow_print("Viktor: but they will not let me")
    slow_print("Viktor: please take this data chip and expose them")
    print()
    while True:
        take_chip= slow_input("take data chip (yes/no)?: ").lower()
        if take_chip == "yes":
            slow_print(f"{name}: thank you Viktor I will make sure to expose them")
            inventory.append("data chip")
            has_chip = True
            break
        elif take_chip == "no":
            slow_print(f"{name}: screw off")
            has_chip = False
            break
        else:
            slow_print("invalid input try again")
elif choice1 == "2":
    slow_print(f"{name}: *ignoring Viktor and continuing*")
    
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
    slow_print(f"{name} is the latest test subject")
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
    player_class = slow_input("select a class: ")
    if player_class == "1":
        slow_print("You picked Combat.")
        slow_print("You rely on raw strength and direct confrontation.")
        slow_print("This path focuses on fighting enemies head on and surviving through force.")
        slow_print("Weapons and medkits will be especially useful to you.")
        player_class = "combat"
        slow_print("You feel a surge of power through your arm.")
        slow_print("A hidden mechanism activates beneath your skin.")
        slow_print("A built in weapon deploys from your arm.")
        slow_print("You are now equipped for direct combat.")
        break
    elif player_class == "2":
        slow_print("You picked Stealth.")
        slow_print("You survive by staying unseen and thinking carefully.")
        slow_print("This path focuses on avoiding detection, bypassing threats, and using disguise.")
        slow_print("A single mistake can expose you, but careful choices make escape much easier.")
        player_class = "stealth"
        break
    elif player_class == "3":
        slow_print("You picked Netrunner.")
        slow_print("You rely on hacking, system control, and sharp thinking.")
        slow_print("This path focuses on terminals, locked systems, and digital access.")
        slow_print("If you use the facility systems correctly, you may escape without direct combat.")
        player_class = "netrunner"
        break
    else:
        slow_print("invalid input")
        
# a function for each class             hard part >:(

def combat():
    global health, power, can_hack, can_stealth, inventory, has_implant_weapon

    health = 120
    power = random.randint(10,30)
    has_implant_weapon = True
    can_hack = False
    can_stealth = False
    inventory.append("implant weapon")

    slow_print("You picked Combat.")
    slow_print("You rely on raw strength and direct confrontation.")
    slow_print("This path focuses on fighting enemies head on and surviving through force.")
    slow_print("Weapons and medkits will be especially useful to you.")

def stealth():
    global health, power, can_hack, can_stealth, inventory, has_implant_weapon

    health = 100
    power = random.randint(5,10)
    has_implant_weapon = False
    can_hack = False
    can_stealth = True

    slow_print("You picked Stealth.")
    slow_print("You rely on patience, precision, and staying unseen.")
    slow_print("This path focuses on avoiding detection, bypassing threats, and using disguise.")
    slow_print("Careful movement and timing will be the key to your survival.")

def netrunner():
    global health, power, can_hack, can_stealth, inventory, has_implant_weapon

    health = 80
    power = random.randint(0,5)
    has_implant_weapon = False
    can_hack = True
    can_stealth = False
    inventory.append("hacking chip")

    slow_print("You picked Netrunner.")
    slow_print("You rely on intelligence, hacking, and system control.")
    slow_print("This path focuses on terminals, locked systems, and digital access.")
    slow_print("If used correctly, the facility itself can become your greatest weapon.")

if player_class == "combat":
    combat()
elif player_class == "stealth":
    stealth()
elif player_class == "netrunner":
    netrunner()
