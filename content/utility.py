import time
from content.dictionaries import *
# utility functions

# instead of the text being spammed as a whole it pastes letter by letter by using a function called slow_print

def slow_print(text, new_line=True):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.001)     #change the value to from 0.1 0.0 for quick test
    
    if new_line:
        print()

# loop through array of text and print them all using slow_print
def slow_print_mlti(texts):
    for text in texts:
        slow_print(text)

# same thing for input but using a function called slow_input
def slow_input(prompt):
    slow_print(prompt, new_line=False)
    return input()

# makes sure user only presses enter
def press_enter():
    while True:
        user_input = slow_input("Press Enter to continue...")
        
        if user_input == "":
            #print("\033c", end="") # to clear terminal after pressing enter need to be reviewd 
            StoryPrograss["TextNum"] += 1 # to increase the story progress
            break
        else:
            slow_print("Invalid input")