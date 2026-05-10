
# dictionaries

player = {
    "name": "",
    "class": "",
    "health": 0,
    "max_health": 0,
    "power": 0,
    "inventory": [],
    "has_chip": False,
    "has_implant_weapon": False,
    "can_hack": False,
    "can_stealth": False
}


GameSettings = {
    "Progress":0, # to store where the player at
    # add save player choices should be here too
    "Not_Defeated_enemy": ["guard 1","guard 2", "drone"] ,
    "OnGoing":True
}
# (not needed)
# guard1 = {
#     "name": "Guard 1",
#     "health": 80,
#     "power": random.randint(10,15),
#     "has_keycard": True,
#     "has_uniform": False
# }

# guard2 = {
#     "name": "Guard 2",
#     "health": 80,
#     "power": random.randint(10,15),
#     "has_keycard": False,
#     "has_uniform": True
# }

# drone = {
#     "name": "Drone",
#     "health": 50,
#     "power": random.randint(15,20)
# }
