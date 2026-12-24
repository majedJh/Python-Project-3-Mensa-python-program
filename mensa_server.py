"""Fake Mensa server for the VE05 practice sheet. Do not change this file.

fetch_menu() behaves like a slow website: every call takes about one
second and returns a brand-new list of dishes.
"""

import time

__author__ = "EPR team"

_MENUS = {
    "Westend": {
        "Mon": [("Spinach lasagne", True, ["gluten", "milk"]),
                ("Schnitzel with fries", False, ["gluten", "egg"]),
                ("Chicken curry", False, ["milk"]),
                ("Lentil soup", True, ["celery"])],
        "Tue": [("Falafel bowl", True, ["sesame"]),
                ("Beef goulash", False, ["celery"]),
                ("Cheese spaetzle", True, ["gluten", "egg", "milk"])],
        "Wed": [("Fish and chips", False, ["fish", "gluten"]),
                ("Pork roast", False, []),
                ("Vegetable stir-fry", True, ["soy", "sesame"])],
        "Thu": [("Pasta arrabbiata", True, ["gluten"]),
                ("Turkey burger", False, ["gluten", "sesame"])],
        "Fri": [("Salmon fillet", False, ["fish"]),
                ("Mushroom risotto", True, ["milk"]),
                ("Green sauce with eggs", True, ["egg", "milk"])],
    },
    "Riedberg": {
        "Mon": [("Pizza margherita", True, ["gluten", "milk"]),
                ("Currywurst", False, ["mustard"])],
        "Tue": [("Chili sin carne", True, []),
                ("Chili con carne", False, [])],
        "Wed": [("Bratwurst", False, ["mustard"]),
                ("Meatballs", False, ["gluten", "egg"]),
                ("Tofu curry", True, ["soy", "peanuts"])],
        "Thu": [("Potato pancakes", True, ["egg"]),
                ("Chicken nuggets", False, ["gluten"])],
        "Fri": [("Vegan burger", True, ["gluten", "soy"]),
                ("Fish sticks", False, ["fish", "gluten"])],
    },
}


def fetch_menu(mensa, day):
    """Return a new list of dishes for mensa on day (takes ~1 second).

    Each dish is a dict with the keys "name" (str), "vegetarian" (bool)
    and "allergens" (list of str). Raises ValueError for an unknown
    mensa or day.

    >>> [d["name"] for d in fetch_menu("Riedberg", "Tue")]
    ['Chili sin carne', 'Chili con carne']
    """
    time.sleep(1)
    if mensa not in _MENUS or day not in _MENUS[mensa]:
        raise ValueError(f"no menu for mensa {mensa!r} on day {day!r}")
    return [{"name": name, "vegetarian": veg, "allergens": list(allergens)}
            for name, veg, allergens in _MENUS[mensa][day]]    

if __name__ == "__main__":
    for dish in fetch_menu("Westend", "Mon"):
        print(dish)
