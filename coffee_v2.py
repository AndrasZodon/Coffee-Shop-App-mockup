# Campus coffee shop v2

# New in v2: drinks can be customized.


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

order_count = 0  # used to give each order a number


def show_menu():
    print("\n--- MENU ---")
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
    global order_count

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

    # 3. Create the order and show a confirmation.
    order_count += 1
    print(f"\nOrder #{order_count} confirmed for {name}:")
    for item in chosen:
        print(f"  - {describe(item)}")


while True:
    print("\n=== CAMPUS COFFEE SHOP ===")
    print("1. Place an order")
    print("0. Quit")
    choice = input("Choose: ").strip()
    if choice == "1":
        place_order()
    elif choice == "0":
        break
    else:
        print("Please choose 1 or 0.")
