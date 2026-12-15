# Campus coffee shop v5

# New in v5: the manager can add and remove menu items.


# The customization options offered for drinks
DRINK_OPTIONS = {
    "Size": ["Small", "Medium", "Large"],
    "Milk": ["Whole", "Oat", "Almond", "Skim"],
    "Temperature": ["Hot", "Iced"],
    "Extra shots": ["0", "1", "2"],
    "Syrup": ["None", "Vanilla", "Caramel", "Hazelnut"],
}

menu = [
    {"name": "Latte", "desc": "Espresso with steamed milk", "price": 4.50, "custom": True},
    {"name": "Americano", "desc": "Espresso with hot water", "price": 3.25, "custom": True},
    {"name": "Drip Coffee", "desc": "Fresh brewed house blend", "price": 2.50, "custom": True},
    {"name": "Blueberry Muffin", "desc": "Baked fresh daily", "price": 2.75, "custom": False},
]

orders = []  # every order placed, oldest first
last_done = None  # the order most recently marked done (used for undo)


def show_menu():
    print("\n--- MENU ---")
    if not menu:
        print("(The menu is empty.)")
    for number, item in enumerate(menu, 1):
        print(f"{number}. {item['name']} - ${item['price']:.2f}  ({item['desc']})")


def choose(values):
    #Show a numbered list and keep asking until a valid number is entered.
    for number, value in enumerate(values, 1):
        print(f"  {number}. {value}")
    while True:
        answer = input("  > ").strip()
        if answer.isdigit() and 1 <= int(answer) <= len(values):
            return values[int(answer) - 1]
        print(f"  Please enter a number from 1 to {len(values)}.")


def customize(item):
    #Ask the customer for each option and return their choices.
    choices = {}
    for option, values in DRINK_OPTIONS.items():
        print(f"\n{option}:")
        choices[option] = choose(values)
    return choices


def describe(item):
    # Turn an ordered item into text, e.g. 'Latte [Size: Large, Milk: Oat]'.
    if not item["choices"]:
        return item["name"]
    details = ", ".join(f"{option}: {value}" for option, value in item["choices"].items())
    return f"{item['name']} [{details}]"


def place_order():
    if not menu:
        print("Sorry, nothing is on the menu right now.")
        return

    # 1. Let the customer pick items until they press Enter.
    chosen = []
    while True:
        show_menu()
        answer = input("Item number to add (press Enter when done): ").strip()
        if answer == "":
            break
        if answer.isdigit() and 1 <= int(answer) <= len(menu):
            entry = menu[int(answer) - 1]
            choices = customize(entry) if entry["custom"] else {}
            chosen.append({"name": entry["name"], "choices": choices})
            print(f"\nAdded {entry['name']}.")
        else:
            print(f"Please enter a number from 1 to {len(menu)}.")

    if not chosen:
        print("Your order is empty, so nothing was placed.")
        return

    # 2. The name is required - keep asking until we get one.
    name = ""
    while name == "":
        name = input("Name for the order: ").strip()
        if name == "":
            print("Please enter a name")

    # 3. Create the order, add it to the list, and show a confirmation.
    order = {"number": len(orders) + 1, "name": name, "items": chosen, "done": False}
    orders.append(order)
    print(f"\nOrder #{order['number']} confirmed for {name}:")
    for item in chosen:
        print(f"  - {describe(item)}")


def get_queue():
    # Orders that are not done yet, still in the order they were placed.
    return [order for order in orders if not order["done"]]


def show_queue():
    print("\n--- ORDER QUEUE ---")
    queue = get_queue()
    if not queue:
        print("No orders in the queue")
    for order in queue:
        print(f"#{order['number']}  {order['name']}")
        for item in order["items"]:
            print(f"     - {describe(item)}")


def mark_done():
    global last_done
    show_queue()
    queue = get_queue()
    if not queue:
        return
    answer = input("Order number to mark done (press Enter to cancel): ").strip()
    if answer == "":
        return
    for order in queue:
        if answer.isdigit() and order["number"] == int(answer):
            order["done"] = True
            last_done = order
            print(f"Order #{order['number']} marked done.")
            return
    print("That order isn't in the queue.")


def undo_done():
    # Put the most recently completed order back in the queue.
    global last_done
    if last_done is None:
        print("Nothing to undo.")
        return
    last_done["done"] = False
    print(f"Order #{last_done['number']} is back in the queue.")
    last_done = None


def check_status():
    answer = input("Order number: ").strip()
    for order in orders:
        if answer.isdigit() and order["number"] == int(answer):
            status = "Ready" if order["done"] else "Being made"
            print(f"Order #{order['number']} for {order['name']}: {status}")
            return
    print("No order with that number.")


def add_item():
    name = input("New item name: ").strip()
    if name == "":
        print("A name is required.")
        return
    desc = input("Description: ").strip()
    try:
        price = float(input("Price: ").strip())
        if price < 0:
            raise ValueError
    except ValueError:
        print("That isn't a valid price.")
        return
    custom = input("Is it a customizable drink? (y/n): ").strip().lower() == "y"
    menu.append({"name": name, "desc": desc, "price": price, "custom": custom})
    print(f"Added {name} to the menu.")


def remove_item():
    show_menu()
    if not menu:
        return
    answer = input("Item number to remove (press Enter to cancel): ").strip()
    if answer == "":
        return
    if answer.isdigit() and 1 <= int(answer) <= len(menu):
        removed = menu.pop(int(answer) - 1)
        print(f"Removed {removed['name']} from the menu.")
    else:
        print(f"Please enter a number from 1 to {len(menu)}.")


while True:
    print("\n=== CAMPUS COFFEE SHOP ===")
    print("1. Place an order")
    print("2. Check order status")
    print("3. View order queue (barista)")
    print("4. Mark an order done (barista)")
    print("5. Undo last 'done' (barista)")
    print("6. Add menu item (manager)")
    print("7. Remove menu item (manager)")
    print("0. Quit")
    choice = input("Choose: ").strip()
    if choice == "1":
        place_order()
    elif choice == "2":
        check_status()
    elif choice == "3":
        show_queue()
    elif choice == "4":
        mark_done()
    elif choice == "5":
        undo_done()
    elif choice == "6":
        add_item()
    elif choice == "7":
        remove_item()
    elif choice == "0":
        break
    else:
        print("Please choose a number from the menu.")
    # End of Prototype
