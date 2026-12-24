# Mensa Menu Cache (EPR-05)

A local caching utility for a simulated university cafeteria (`mensa_server`) built for the "Introduction to Programming" (EPR) course at Goethe University Frankfurt (Winter Semester 2026/27). It stores fetched daily menus in memory to avoid repeated server calls, provides in-place filtering and allergen-warning helpers, and aggregates multi-day schedules into a weekly dictionary.

**Date:** [25/11/2026]

## Table of contents

- [Overview](#overview)
  - [Functionality](#functionality)
  - [Screenshot](#screenshot)
- [Build process](#build-process)
  - [Built with](#built-with)
  - [What I learned](#what-i-learned)
  - [Continued development](#continued-development)

## Overview

### Functionality

- **Menu caching (`get_menu(mensa, day, cache={})`):**
  - Uses a `(mensa, day)` tuple as a dictionary key in a persistent default `cache` dict to store results from `mensa_server.fetch_menu(mensa, day)`.
  - On a cache miss, fetches the menu, prints `"fetched"`, stores it under `cache[key]`, and returns a `copy.deepcopy(menu)` so downstream mutations do not alter the cached entry.
  - On a cache hit, prints `"cached"` and returns `cache.get(key)`.
- **In-place vegetarian filter (`remove_meat(menu=[])`):**
  - Iterates over a shallow slice copy (`menu[:]`) so removing non-vegetarian dishes (`not i["vegetarian"]`) in place does not shift indices or skip consecutive meat dishes.
  - Mutates the passed list directly and returns `None`.
- **Allergen warning (`warn(menu, allergen=[])`):**
  - Iterates through each dish dictionary in `menu` and appends `"!"` to `i["name"]` whenever `len(i["allergens"]) > 0`.
  - Mutates the dish dictionaries in place and returns `None` (the `allergen` parameter is currently unused).
- **Weekly view (`get_week(mensa, *days, vegetarian=False)`):**
  - Accepts a cafeteria name, any number of day arguments via `*days`, and a keyword-only `vegetarian` flag.
  - Calls `get_menu(mensa, day)` for each requested day, filters out meat dishes with `remove_meat(menu)` when `vegetarian=True`, and returns a dictionary mapping each day name to its menu list.
- **Entry point (`if __name__ == "__main__":`):**
  - Prints sample weekly outputs for `get_week("Westend", "Mon", "Tue", "Wed")` and `get_week("Riedberg", "Fri", vegetarian=True)`, with commented-out checks for `get_menu`, `remove_meat`, and `warn`.

### Screenshot

![Project screenshot](screenshots/Screenshot%202026-12-24%20145151.png)

## Build process

### Built with

- Python 3.12+
- `copy` (standard library)
- `mensa_server` (course-provided starter module)

### What I learned

- Using a mutable default argument (`cache={}`) intentionally to persist cached dictionary entries across function calls, paired with hashable `(mensa, day)` tuple keys instead of unhashable lists.
- Understanding Python's call-by-object model and list aliasing—specifically how mutating a returned list or nested dish dictionary can silently corrupt a shared cache unless copies are isolated.
- Differentiating between shallow slice copies (`menu[:]`) to safely remove elements while iterating and `copy.deepcopy()` to isolate nested dictionaries inside lists.
- Working with variadic positional arguments (`*days`) and keyword-only parameters (`vegetarian=False`) to design flexible function signatures.

### Continued development

- Return `copy.deepcopy(cache.get(key))` on cache hits inside `get_menu()` as well as on cache misses; right now, a cache hit returns the stored reference directly, allowing callers (such as repeated `get_week(..., vegetarian=True)` calls or `warn()`) to mutate the cached menu.
- Update `warn(menu, allergen)` to check whether the specified `allergen` is present in `i["allergens"]` and append `" (!)"` as intended, removing the mutable default `allergen=[]`.
- Replace the mutable default `menu=[]` in `remove_meat()` with a required parameter, validate inputs (for example, unhashable `mensa`/`day` arguments or non-dict `cache`), and remove stray debug `print()` calls if the module is reused quietly.
- Add `time.perf_counter()` benchmarks to measure cache hit vs. miss timing, along with automated test assertions covering consecutive meat dishes, nested-dict mutation safety, and `get_week()` side-effect checks.
- Clean up minor style and PEP 8 details: simplify `if (key) in cache.keys():` to `if key in cache:`, rename `menuDict` to `menu_dict`, replace `menuDict.update({day: menu})` with `menu_dict[day] = menu`, and fix docstring formatting/typos.