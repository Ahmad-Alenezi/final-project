from content.utility import *
from content.dictionaries import *
import json as json


with open('content/story.json') as f:
    story = json.load(f)["story"]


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
    

