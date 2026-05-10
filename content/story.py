from content.utility import *
from content.dictionaries import *
import json as json

from content.item import *
from content.classes import *
from content.gameplay import *
from content.combat_enemy import *
import hashlib


with open('content/story.json', 'rb') as f:
        story = json.load(f)["story"]
        f.seek(0)
        digest = hashlib.file_digest(f, "sha256")

def fileLoad_check():
    if digest.hexdigest() == "09d8743d136abe6195a4dede81646052f298859b83750aa037ffcc354a89de88":
        log(f"Story is loaded")
        return True
    else:
        GameSettings["OnGoing"] = False
        log(f"Story is broken")
        print("story is corrupted")
        return False
    




def rooms_select():
    # going to next room
    slow_print("hallway splits into 3 directions")
    slow_print("each looks different")
    slow_print("you do not fully know what is inside")
    print()
    while GameSettings["OnGoing"]:
        options2 = Choiceshandler(["Server room","Security Wing","Vent","view inventory","Settings"], "pick your option: ", ["1","2","3","4","5"])

        if options2 == "1":
            if player["class"] == "combat" or player["class"] == "stealth":
                useless_room("server room")
            else:
                continue

        elif options2 == "2":
            result = security_wing() # it handel all classes without having to write each case
            if result == "dead":
                GameSettings["OnGoing"] = False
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

        elif options2 == "5":
            settings()         

def bossFight():
    end = adam_smasher_scene()

    if end == "dead":
        slow_print_mlti(story[36]["content"])
    elif end == "escaped":
        if player["has_chip"] == True :
            slow_print_mlti(story[37]["content"])
        else: 
            slow_print_mlti(story[35]["content"])
    log("Game ended")
    GameSettings["OnGoing"] = False
    
def StartStory():

    if (player["name"] == ""):
        player["name"] = Choiceshandler([], "enter your name: ","*")
    for i in range(GameSettings["Progress"], 8):

        if (not GameSettings["OnGoing"]):
            break

        
        #intro for the story
        if (i == 4):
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
        
        elif (i == 5):
            # class selection
            slow_print_mlti(story[42]["content"])
            class_choice = Choiceshandler(["combat", "stealth","netrunner"],"select a class: ",["1","2","3"])
            if class_choice == "1":
                combat()
            elif class_choice == "2":
                stealth()
            elif class_choice == "3":
                netrunner()
        elif (i == 6):
            rooms_select()
        elif (i == 7):
            # nothing for now
            bossFight()
        else:
            slow_print_mlti(story[i]["content"])
        
        press_enter()




'''
def StartStory():
    player["name"] = Choiceshandler([], "enter your name: ","*")
    slow_print("Project: Zero Day")
    press_enter()

    #intro for the story
    slow_print_mlti(story[0]["content"])
    press_enter()

    # going to hallway
    slow_print_mlti(story[1]["content"])
    press_enter()

    # talking to viktor the ripperdoctor and scientist
    slow_print_mlti(story[2]["content"])
    press_enter()
    slow_print_mlti(story[3]["content"])
    

'''