from menu_item import MenuItem
from order import Order


def load_data(filename="cafeteria_data.txt"):
    default_menu = {
        101: MenuItem(101, "Sandwich", 5.0, 20),
        102: MenuItem(102, "Juice", 3.0, 15),
        103: MenuItem(103, "Salad", 7.0, 10),
        104: MenuItem(104, "Coffee", 2.0, 25)
    }

    default_orders = []

    try:
        with open(filename, "r") as file:
            lines = file.readlines()

    except FileNotFoundError:
        print("Saved file not found. Starting fresh.")
        return default_menu, default_orders

    finally:
        print("Load operation finished.")

    menu_items = {}
    loaded_orders = []
    current_loaded_order = None
    section = ""

    for line in lines:
        line = line.strip()

        if line == "[MENU]":
            section = "MENU"

        elif line == "[ORDERS]":
            section = "ORDERS"

        elif section == "MENU":
            parts = line.split("|")

            try:
                if len(parts) == 4:
                    item_code = int(parts[0])
                    name = parts[1]
                    price = float(parts[2])
                    quantity = int(parts[3])

                    if price > 0 and quantity >= 0:
                        menu_items[item_code] = MenuItem(
                            item_code, name, price, quantity
                        )
                    else:
                        print("Invalid menu data.")

            except ValueError:
                print("Invalid menu data.")

        elif section == "ORDERS":
            if line == "ORDER":
                current_loaded_order = Order()
                current_loaded_order.confirmed = True
                loaded_orders.append(current_loaded_order)

            elif current_loaded_order is not None:
                parts = line.split("|")

                try:
                    if len(parts) == 3:
                        item_code = int(parts[0])
                        quantity = int(parts[1])
                        price = float(parts[2])

                        if item_code not in menu_items:
                            print("Item code not found in menu.")

                        elif quantity <= 0:
                            print("Invalid order quantity.")

                        elif price <= 0:
                            print("Invalid order price.")

                        else:
                            current_loaded_order.confirmed_items[item_code] = {
                                "quantity": quantity,
                                "price": price
                            }

                except ValueError:
                    print("Invalid order data.")

    if len(menu_items) == 0:
        menu_items = default_menu
    else:
        print("Menu data loaded successfully.")

    print("Orders loaded successfully.")

    return menu_items, loaded_orders
