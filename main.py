import time
import random

import content.story as Story
from content.utility import *
from content.dictionaries import *
from content.item import *
from content.classes import *
from content.gameplay import *
from content.combat_enemy import *






print("\033c", end="")
slow_print("#################     ZERO DAY      #################")
print()
slow_print("#################          #################")
print()
menu = Choiceshandler(["       Start new game", "       Load game","       Exit game"],"pick an option: ",["1","2","3"])
if (Story.fileLoad_check() == True):
    if (menu == "1"):
        # main game flow
        log("#################   Start new game   #################")
        Story.StartStory() # ask for user name inside
    elif (menu == "2"):
        load()
        log("#################  Load game start   #################")
        Story.StartStory() # ask for user name inside
else:
    print("The Story is broken and need to be fixed")

