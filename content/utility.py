import time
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
    for text in texts:
        slow_print(text.replace("{player['name']}",player["name"]))

# same thing for input but using a function called slow_input
def slow_input(prompt):
    slow_print(prompt, new_line=False)
    return input()

# makes sure user only presses enter
def press_enter():
    while True:
        user_input = slow_input("Press Enter to continue...")
        
        if user_input == "":
            print("\033c", end="") # to clear terminal after pressing enter need to be reviewd 
            StoryPrograss["TextNum"] += 1 # to increase the story progress
            break
        else:
            slow_print("Invalid input")
def Choiceshandler(choices,msg,output):
    for i in range(1,len(choices)+1):
        c=choices[i-1]
        print(f"{i}-{c}")
    while True:
        user_choice=int(input(msg))    
        if user_choice <= len(choices) and user_choice > 0 : 
            break
        print("Wrong choice")
    return str(user_choice)
