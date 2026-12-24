__author__ = "9078084, Aljajeh"
# Made with no ai <3

from mensa_server import fetch_menu
import copy

# start functions


def get_menu(mensa, day, cache={}):
    """ "take the deisired mensa and day from the user, and optionally a cached dictionary
    fetches the given mensa's menu at the specific day and caches it, or retrievs from the cache
    if cached already. Returns a menu list"""
    key = (mensa, day)

    if (key) in cache.keys():
        print("cached")
        return cache.get(key)

    menu = fetch_menu(mensa, day)
    cache[key] = menu
    print("fetched")

    # return menu before the fix
    return copy.deepcopy(menu)


def remove_meat(menu=[]):
    """removes the meat dishes from a given menu, returns none"""
    for i in menu[
        :
    ]:  # used the empty slice shallow copy method so the removing of the element doesn't
        # affect the indexing of the list and therefore the whole loop
        if not i["vegetarian"]:
            menu.remove(i)


def warn(menu, allergen=[]):
    """adds an exclamation mark at the end of the name of any dish that has allergens, returns none"""
    for i in menu:
        if len(i["allergens"]) > 0:
            i["name"] = i["name"] + "!"


def get_week(mensa, *days, vegetarian=False):
    """takes the desired mensa and the days, and optionally if vegitarian. returns a dictionary where
    the key is name of the day and value is the menu for this specific day in the desired mensa. removes
    the meat dishes if vegetarian=True"""
    menuDict = {}
    for day in days:
        menu = get_menu(mensa, day)
        if vegetarian:
            remove_meat(menu)
        menuDict.update({day: menu})

    return menuDict


# end functions
# start main + testers

if __name__ == "__main__":
    anna = get_menu("Westend", "Mon")
    remove_meat(anna)
    print(anna)
    ben = get_menu("Westend", "Wed")
    warn(ben)
    print(ben)
    print(get_week("Westend", "Mon", "Tue", "Wed"))
    print(get_week("Riedberg", "Fri", vegetarian=True))
