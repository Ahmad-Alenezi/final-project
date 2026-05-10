import time
import json
import hashlib
from content.dictionaries import *
# utility functions

# instead of the text being spammed as a whole it pastes letter by letter by using a function called slow_print

def slow_print(text, new_line=True):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.00)     #change the value to from 0.1 0.0 for quick test
    
    if new_line:
        print()

# loop through array of text and print them all using slow_print
def slow_print_mlti(texts):
    print("========================================")
    for text in texts:
        slow_print(text.replace("{player['name']}",player["name"]))
    print("========================================")

# same thing for input but using a function called slow_input
def slow_input(prompt):
    slow_print(prompt, new_line=False)
    return input()

# makes sure user only presses enter
def press_enter():
    user_input = Choiceshandler([],"Type (S) for settings or Press Enter to continue.. ",["","s"]) # 
    if user_input == "":
        print("\033c", end="") # to clear terminal after pressing enter need to be reviewd 
        GameSettings["Progress"] += 1 # to increase the story progress
    elif user_input == "s":
        settings()


def log(Text):
     with open("content/audit_log.txt", "r+") as file:
            file.readlines()
            file.write(f"[{time.localtime().tm_hour}:{time.localtime().tm_min}:{time.localtime().tm_sec}] ")
            file.write(f"{Text}\n")
# You first pass choices such as ["Yes", "No", "IDK"] and then the msg such as "what we will you do ??" and then the kind of output you want from the use like [1,2,3,4] or ["Yes", "No"]
# we can pass nothing to choises and make the msg have the option like Choiceshandler([], "Do you want to go (Yes/NO)", ["Yes", "No", "Y", "N", "yes","no","NO","YES"]) # look how the first was just [] without any choices 
def Choiceshandler(choices,msg,output):
    # print choices that use can take
    for i in range(1,len(choices)+1):
        c= choices[i-1]
        slow_print(f"{i}-{c}")


    # take user choice and make sure its valid, if not it will ask again
    user_choice = input(msg).lower()
    if user_choice in output or output == "*" : 
        print("\033c", end="") # to clear terminal after pressing enter need to be reviewd 
        log(f"user choose: {user_choice}")
        
        return user_choice
    else:
        log(f"user choose wrong choice: {user_choice}")
        slow_print("Wrong choice you must choose ") # we can replace it with "invalid input"
        return Choiceshandler(choices,msg,output) # if the choice was wrong (Not par of output) it will just call it self again until its right
    
def settings():
    C = Choiceshandler(["Resume","Save","Quit" ], "Select an option: " , ["1","2","3"])

    if C == "1":
        return
    elif C == "2":
        Save()
        return # save function
    elif C == "3":
        GameSettings["OnGoing"] = False



def Save():
    save_data = {
        "player": player,
        "GameSettings": GameSettings
    }

    with open("content/save_data.json", "w") as save_file:
        json.dump(save_data, save_file)
    log("game was saved")
    slow_print("Game Saved Successfully")


def load():
    try:
        with open("content/save_data.json", "r") as save_file:
            save_data = json.load(save_file)

        playerNew = save_data["player"]
        GameSettingsNew = save_data["GameSettings"]

        for new in playerNew.keys():
            player[new] = playerNew[new] 

        for new in GameSettingsNew.keys():
            GameSettings[new] = GameSettingsNew[new] 

        slow_print("Game Loaded Successfully")
        log("game was loaded")
    except:
        slow_print("No save file found")
    
