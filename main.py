"""
THE LITTLE CAULDRON: Potion Shop Simulator
==========================================
A beginner-friendly terminal game made for the Code in Place final project.

You run a tiny magical potion shop. Each day, customers visit with potion
orders. Check the recipe book, craft potions from your ingredients, and
earn gold and reputation. Restock at the ingredient market between days!

How the code is organized:
    1. Imports and game settings (constants)
    2. Game data (recipes, customers, dialogues)
    3. Display helpers (title, intro, inventory, recipe book)
    4. Game logic (orders, crafting, market)
    5. Game flow (menus, daily loop, ending)
    6. main() - where the game starts
"""

import random


# =============================================================================
# 1. GAME SETTINGS (constants - values that never change while the game runs)
# =============================================================================

CUSTOMERS_PER_DAY = 3   # How many customers visit the shop each day
TOTAL_DAYS = 5          # How many days the game lasts
STARTING_GOLD = 20      # Gold the player starts with (used at the market)


# =============================================================================
# 2. GAME DATA
# =============================================================================

# Recipe book: a dictionary inside a dictionary.
# Each potion has the ingredients it needs and the gold reward it pays.
RECIPES = {
    "Healing Potion": {
        "ingredients": {"Moonflower": 1, "Crystal Water": 1},
        "reward": 15,
    },
    "Energy Potion": {
        "ingredients": {"Fire Mushroom": 1, "Crystal Water": 1},
        "reward": 20,
    },
    "Magic Potion": {
        "ingredients": {"Stardust": 1, "Moonflower": 1},
        "reward": 25,
    },
}

# How much each ingredient costs at the market (in gold)
INGREDIENT_PRICES = {
    "Moonflower": 5,
    "Crystal Water": 4,
    "Fire Mushroom": 6,
    "Stardust": 8,
}

# Possible customer names (one is picked at random for each visit)
CUSTOMER_NAMES = [
    "Old Man Bram",
    "Pip the Apprentice",
    "Lady Elowen",
    "Captain Thorne",
    "Mira the Baker",
    "Finn the Bard",
]

# Possible things a customer might say. {potion} is filled in later
# using .format(), so the customer can mention the potion they want.
DIALOGUES = [
    "Good day! I'd like a {potion}, please.",
    "Oh dear, I really need a {potion} today!",
    "I heard you make the best potions. One {potion}, if you don't mind?",
    "Quick, quick! A {potion} before the sun sets!",
]


# =============================================================================
# 3. DISPLAY HELPERS (functions that only print things to the screen)
# =============================================================================

def show_title():
    """Print the ASCII art title screen."""
    # The r before the quotes makes this a "raw" string, so backslashes
    # in the ASCII art are printed as-is instead of being special characters.
    print(r"""
  _____ _   _ _____   _     ___ _____ _____ _     _____
 |_   _| | | | ____| | |   |_ _|_   _|_   _| |   | ____|
   | | | |_| |  _|   | |    | |  | |   | | | |   |  _|
   | | |  _  | |___  | |___ | |  | |   | | | |___| |___
   |_| |_| |_|_____| |_____|___| |_|   |_| |_____|_____|

     ____    _   _   _ _     ____  ____   ___  _   _
    / ___|  / \ | | | | |   |  _ \|  _ \ / _ \| \ | |
   | |     / _ \| | | | |   | | | | |_) | | | |  \| |
   | |___ / ___ \ |_| | |___| |_| |  _ <| |_| | |\  |
    \____/_/   \_\___/|_____|____/|_| \_\\___/|_| \_|
    """)
    print("          ~ A Cozy Potion Shop Simulator ~\n")


def show_intro():
    """Print a short introduction to the game."""
    print("Welcome to a quiet little corner of the magical village!")
    print("You run a tiny potion shop. Customers will come in with")
    print("requests, and it's up to you to brew the right potions,")
    print("earn gold, and build your reputation.\n")


def how_to_play():
    """Print the game instructions (main menu option 2)."""
    print("\n=== HOW TO PLAY ===")
    print(f"1. The game lasts {TOTAL_DAYS} days.")
    print(f"2. Each day, {CUSTOMERS_PER_DAY} customers visit your shop.")
    print("3. Each customer asks for one potion.")
    print("4. Check the recipe book to see what ingredients you need.")
    print("5. Craft the potion to earn gold and reputation,")
    print("   or politely reject the order.")
    print("6. Visit the market in the morning to buy more ingredients.")
    print("7. Watch your inventory. Ingredients run out!\n")


def show_inventory(inventory):
    """Print every ingredient the player owns and how many."""
    print("\n=== YOUR INVENTORY ===")
    # .items() gives us each key (ingredient) and value (amount) together
    for ingredient, amount in inventory.items():
        print(f"  {ingredient}: {amount}")
    print()


def show_recipe_book():
    """Print all potion recipes with their ingredients and rewards."""
    print("\n=== RECIPE BOOK ===")
    for potion, info in RECIPES.items():
        # Build a list of text like "1 Moonflower", then join with " + "
        parts = []
        for ingredient, amount in info["ingredients"].items():
            parts.append(f"{amount} {ingredient}")
        needs = " + ".join(parts)
        print(f"  {potion}: {needs} -> {info['reward']} gold")
    print()


def show_status(player):
    """Print the player's current gold and reputation."""
    print(f"💰 Gold: {player['gold']}   ⭐ Reputation: {player['reputation']}\n")


# =============================================================================
# 4. GAME LOGIC
# =============================================================================

def create_inventory():
    """Return a new inventory dictionary with the starting ingredients."""
    return {
        "Moonflower": 3,
        "Crystal Water": 3,
        "Fire Mushroom": 3,
        "Stardust": 3,
    }


def create_player(name):
    """Return a new player dictionary with starting gold and zero reputation."""
    return {"name": name, "gold": STARTING_GOLD, "reputation": 0}


def ask_player_name():
    """Ask for the player's name and welcome them."""
    # .strip() removes extra spaces at the start and end
    name = input("What is your name, shopkeeper? ").strip()
    if name == "":
        name = "Traveler"  # Backup name if the player just presses Enter
    print(f"\nWelcome to The Little Cauldron, {name}! Your shop is open. ✨\n")
    return name


def generate_order():
    """Pick a random customer and a random potion. Return both."""
    name = random.choice(CUSTOMER_NAMES)
    # random.choice needs a list, so we convert the dictionary keys to one
    potion = random.choice(list(RECIPES.keys()))
    return name, potion


def show_customer(name, potion):
    """Show the customer entering the shop and saying what they want."""
    line = random.choice(DIALOGUES).format(potion=potion)
    print(f"\n🚪 *The shop bell jingles.* {name} walks in.")
    print(f'{name}: "{line}"\n')


def get_missing_ingredients(potion, inventory):
    """Return a list of the ingredients the player is missing for a potion.

    An empty list means the player has everything needed.
    """
    missing = []
    for ingredient, needed in RECIPES[potion]["ingredients"].items():
        if inventory[ingredient] < needed:
            missing.append(ingredient)
    return missing


def craft_potion(potion, inventory, player):
    """Try to craft a potion.

    Returns True if the potion was crafted, False if ingredients are missing.
    """
    # Step 1: check first, BEFORE changing anything in the inventory
    missing = get_missing_ingredients(potion, inventory)

    if missing:
        print("\n❌ You don't have enough ingredients!")
        print("   Missing: " + ", ".join(missing))
        print("   You can reject this order instead.\n")
        return False

    # Step 2: take the ingredients out of the inventory
    # (inventory is a dictionary, so changing it here also changes it in main)
    for ingredient, needed in RECIPES[potion]["ingredients"].items():
        inventory[ingredient] -= needed

    # Step 3: pay the player in gold and reputation
    reward = RECIPES[potion]["reward"]
    player["gold"] += reward
    player["reputation"] += 1

    print(f"\n🧪 *Bubble, bubble...* You brewed a {potion}!")
    print(f"   +{reward} gold, +1 reputation")
    return True


def visit_market(inventory, player):
    """Let the player spend gold to buy ingredients, one at a time."""
    items = list(INGREDIENT_PRICES.keys())
    leave_number = len(items) + 1  # The last menu number is "Leave market"

    print("\n=== INGREDIENT MARKET ===")
    while True:
        show_status(player)

        # enumerate(..., start=1) numbers the items starting from 1
        for number, ingredient in enumerate(items, start=1):
            price = INGREDIENT_PRICES[ingredient]
            owned = inventory[ingredient]
            print(f"{number}. {ingredient} - {price} gold (you have {owned})")
        print(f"{leave_number}. Leave market")

        choice = input(f"Buy which ingredient? (1-{leave_number}): ")

        # .isdigit() stops the program from crashing if the player types letters
        if not choice.isdigit():
            print("Oops! Please type a number.\n")
            continue  # Skip the rest and show the market again

        number = int(choice)
        if number == leave_number:
            print("You head back to the shop.\n")
            break
        elif 1 <= number <= len(items):
            # Menu starts at 1 but list index starts at 0, so subtract 1
            ingredient = items[number - 1]
            price = INGREDIENT_PRICES[ingredient]
            if player["gold"] >= price:
                player["gold"] -= price
                inventory[ingredient] += 1
                print(f"\n🛒 Bought 1 {ingredient} for {price} gold.\n")
            else:
                print("\n❌ Not enough gold!\n")
        else:
            print("Oops! That number isn't on the list.\n")


# =============================================================================
# 5. GAME FLOW (menus, the daily loop, and the ending)
# =============================================================================

def main_menu():
    """Show the main menu.

    Returns True if the player wants to start the game,
    or False if the player chooses to exit.
    """
    while True:
        print("=== MAIN MENU ===")
        print("1. Start Game")
        print("2. How to Play")
        print("3. Exit")
        choice = input("Choose an option (1-3): ")

        if choice == "1":
            return True
        elif choice == "2":
            how_to_play()
        elif choice == "3":
            print("Goodbye, and may your cauldron always bubble!")
            return False
        else:
            print("Oops! Please type 1, 2, or 3.\n")


def morning_menu(day, inventory, player):
    """Morning menu before the shop opens. Returns when the player opens the shop."""
    print(f"\n========== DAY {day} of {TOTAL_DAYS} ==========")
    while True:
        show_status(player)
        print("1. Open the shop")
        print("2. Visit ingredient market")
        print("3. Open recipe book")
        print("4. Check inventory")
        choice = input(("Choose (1-4): "))
        
        if choice == "1":
            return  # Leave the menu and start the day
        elif choice == "2":
            visit_market(inventory, player)
        elif choice == "3":
            show_recipe_book()
        elif choice == "4":
            show_inventory(inventory)
        else:
            print("Oops! Please type 1, 2, 3, or 4.\n")


def handle_order(name, potion, inventory, player):
    """Let the player decide what to do about one customer's order.

    Returns True if the order was fulfilled, False if it was rejected.
    """
    while True:
        print(f"What will you do about {name}'s order ({potion})?")
        print("1. Craft and fulfill the order")
        print("2. Reject the order")
        print("3. Open recipe book")
        print("4. Check inventory")
        choice = input("Choose (1-4): ")

        if choice == "1":
            if craft_potion(potion, inventory, player):
                print(f'{name}: "Wonderful! Thank you so much!"\n')
                show_status(player)
                return True
            # If crafting failed, there is no return here, so the loop
            # repeats and the player can choose again (e.g. reject).
        elif choice == "2":
            print(f'\n{name}: "Oh... that\'s alright. Maybe next time."\n')
            return False
        elif choice == "3":
            show_recipe_book()
        elif choice == "4":
            show_inventory(inventory)
        else:
            print("Oops! Please type 1, 2, 3, or 4.\n")


def run_day(inventory, player):
    """Run one full day: serve each customer, then show a summary."""
    fulfilled = 0  # Counts how many orders the player completed today

    for number in range(1, CUSTOMERS_PER_DAY + 1):
        print(f"\n--- Customer {number} of {CUSTOMERS_PER_DAY} ---")
        name, potion = generate_order()
        show_customer(name, potion)
        if handle_order(name, potion, inventory, player):
            fulfilled += 1

    print("🌙 The shop closes for the day.")
    print("\n=== END OF DAY SUMMARY ===")
    print(f"Orders fulfilled: {fulfilled} of {CUSTOMERS_PER_DAY}")
    show_status(player)
    show_inventory(inventory)


def show_ending(player):
    """Show the final results and give the player a title."""
    print("\n" + "=" * 36)
    print("        THE LITTLE CAULDRON")
    print("          FINAL RESULTS")
    print("=" * 36)
    print(f"Shopkeeper: {player['name']}")
    show_status(player)

    # Pick a title based on both gold and reputation.
    # Feel free to change these numbers to make the game easier or harder!
    if player["gold"] >= 120 and player["reputation"] >= 12:
        title = "Legendary Potion Master 🏆"
    elif player["gold"] >= 60 and player["reputation"] >= 7:
        title = "Respected Village Shopkeeper 🌟"
    else:
        title = "Hopeful Apprentice 🌱"

    print(f"Your title: {title}")
    print("\nThanks for playing!\n")


# =============================================================================
# 6. MAIN - where the game starts
# =============================================================================

def main():
    """Run the whole game from start to finish."""
    show_title()
    show_intro()

    # If the player chose Exit, main_menu() returns False and we stop here
    if not main_menu():
        return

    # Set up the player and starting inventory
    player_name = ask_player_name()
    player = create_player(player_name)
    inventory = create_inventory()

    # Play every day: morning menu first, then the customers
    for day in range(1, TOTAL_DAYS + 1):
        morning_menu(day, inventory, player)
        run_day(inventory, player)
        if day < TOTAL_DAYS:
            input("Press Enter to start the next day...")

    show_ending(player)


# This line makes sure main() only runs when you run this file directly
# (and not when the file is imported by another Python file).
if __name__ == "__main__":
    main()