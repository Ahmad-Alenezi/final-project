from content.utility import *
from content.dictionaries import *
from content.item import *

# inventory function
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
        slow_print("Type an item name to inspect or use it.")
        slow_print("Type (back) to leave.")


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
                slow_print("Your implant weapon is built in and may activate during attacks.")
                slow_print("It has a chance to deal 20 extra damage.")
            elif item_choice == "flash bomb" and "flash bomb" in player["inventory"]:
                slow_print("A flash bomb blinds and stuns an enemy.")
                slow_print("You can only use it during battle.")

            elif item_choice == "hacking chip" and "hacking chip" in player["inventory"]:
                slow_print("The hacking chip can destroy drones and may stun guards.")
                slow_print("You can only use it during battle.")

            else:
                slow_print("Invalid choice.")

        else:
            if item_choice == "medkit" and "medkit" in player["inventory"]:
                medkit()
                break

            elif item_choice == "data chip" and "data chip" in player["inventory"]:
                data_chip()

            elif item_choice == "implant weapon" and "implant weapon" in player["inventory"]:
                slow_print("Your implant weapon is built in and may activate during attacks.")
                slow_print("It has a chance to deal 20 extra damage.")

            elif item_choice == "flash bomb" and "flash bomb" in player["inventory"]:
                use_flash_bomb(player, enemy)
                slow_print("You can still attack this turn.")
                return "keep_turn"

            elif item_choice == "hacking chip" and "hacking chip" in player["inventory"]:
                use_hacking_chip(player, enemy)
                slow_print("You can still attack this turn.")
                return "keep_turn"

            else:
                slow_print("Invalid choice.")

