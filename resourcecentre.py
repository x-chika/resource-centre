# ============================================================
# Resource Centre System
# ============================================================

from dataclasses import dataclass

MENU_MIN, MENU_MAX = 0, 5

CATEGORIES = {1: "Camera", 2: "Laptop"}


@dataclass
class Item:
    tag: str
    description: str
    available: bool = True
    due_date: str = ""


inventory = {
    "Camera": [
        Item("C001", "Nikon COOLPIX L32"),
        Item("C002", "Canon PowerShot A4000 IS"),
        Item("C003", "Olympus TG-6 Tough"),
    ],
    "Laptop": [
        Item("L001", "Lenovo Yoga Pro 7"),
        Item("L002", "ASUS Vivobook"),
        Item("L003", "HP Pavilion Plus 14"),
    ],
}


# ---------- helpers ----------
def read_int(prompt):
    """Keep asking until the user enters an integer."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a number.")


def print_banner(title):
    print(f"\n{'=' * 46}\n{title}\n{'=' * 46}")


def choose_category():
    """Return the chosen category name, or None if invalid."""
    print("\nItem types:")
    for number, name in CATEGORIES.items():
        print(f"{number}. {name}")
    choice = read_int("Enter option to select item type >")
    category = CATEGORIES.get(choice)
    if category is None:
        print("Invalid item type.")
    return category


def find_item(category, tag):
    return next((i for i in inventory[category] if i.tag == tag), None)


def tag_exists(tag):
    return any(find_item(cat, tag) for cat in inventory)


def count_available(items):
    return sum(item.available for item in items)


# ---------- actions ----------
def add_item():
    print_banner("Add an item")
    category = choose_category()
    if category is None:
        return
    tag = input("Enter asset tag >").strip()
    if tag_exists(tag):
        print(f"Asset tag {tag} already exists.")
        return
    description = input("Enter description >").strip()
    inventory[category].append(Item(tag, description))
    print(f"{category} added.")


def display_available():
    print_banner("Display available items")
    for items in inventory.values():
        for item in items:
            if item.available:
                print(item.tag, item.description)


def loan_item():
    print_banner("Loan an item")
    category = choose_category()
    if category is None:
        return
    for item in inventory[category]:
        if item.available:
            print(item.tag, item.description)
    tag = input("Enter asset tag >").strip()
    due_date = input("Enter due date >").strip()
    item = find_item(category, tag)
    if item is None:
        print(f"{category} {tag} not found.")
    elif not item.available:
        print(f"{category} {tag} is already on loan.")
    else:
        item.available = False
        item.due_date = due_date
        print(f"{category} {tag} loaned out.")


def return_item():
    print_banner("Return an item")
    category = choose_category()
    if category is None:
        return
    tag = input("Enter asset tag >").strip()
    item = find_item(category, tag)
    if item is None:
        print(f"{category} {tag} not found.")
    elif item.available:
        print(f"{category} {tag} was not on loan.")
    else:
        item.available = True
        item.due_date = ""
        print(f"{category} {tag} returned.")


def show_counts():
    for category, items in inventory.items():
        print(f"{category}s available: {count_available(items)}")


ACTIONS = {
    1: add_item,
    2: display_available,
    3: loan_item,
    4: return_item,
    5: show_counts,
}


# ---------- menu / main ----------
def menu():
    while True:
        print(f"\n{'=' * 46}")
        print("RESOURCE CENTRE SYSTEM:")
        print("1. Add item")
        print("2. Display available items")
        print("3. Loan item")
        print("4. Return item")
        print("5. Show how many items are available")
        print("0. Quit")
        choice = read_int("Enter your choice >")
        if MENU_MIN <= choice <= MENU_MAX:
            return choice
        print("Invalid choice, please enter again.")


def main():
    choice = menu()
    while choice != 0:
        ACTIONS[choice]()
        choice = menu()
    print("Good bye.")


if __name__ == "__main__":
    main()