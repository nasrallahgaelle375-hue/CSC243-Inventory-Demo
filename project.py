class MenuItem:
    def __init__(self, item_code, name, price, quantity):
        self.item_code = item_code
        self.name = name
        self.price = price
        self.quantity = quantity

    def has_stock(self, requested_qty):
        if requested_qty > 0 and requested_qty <= self.quantity:
            return True
        else:
            return False

    def reduce_stock(self, requested_qty):
        if self.has_stock(requested_qty):
            self.quantity -= requested_qty
            return True
        else:
            return False


class Order:
    def __init__(self):
        self.items = {}
        self.confirmed = False
        self.confirmed_items = {}

    def __calculate_discount(self, subtotal):
        if subtotal >= 50:
            return subtotal * 0.10
        else:
            return 0

    def calculate_discount(self, subtotal):
        return self.__calculate_discount(subtotal)

    def add_item(self, item, quantity):
        if self.confirmed:
            print("This order is already confirmed.")
            return

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        if item.item_code in self.items:
            new_quantity = self.items[item.item_code] + quantity
        else:
            new_quantity = quantity

        if item.has_stock(new_quantity):
            self.items[item.item_code] = new_quantity
            print("Item added successfully.")
        else:
            print("Not enough stock available.")

    def update_quantity(self, item_code, new_quantity, menu_items):
        if self.confirmed:
            print("This order is already confirmed.")
            return

        if item_code not in self.items:
            print("Item not found in current order.")
            return

        if new_quantity < 0:
            print("Quantity cannot be negative.")
            return

        if new_quantity == 0:
            del self.items[item_code]
            print("Item removed from order.")
            return

        if item_code not in menu_items:
            print("Item not found in menu.")
            return

        if menu_items[item_code].has_stock(new_quantity):
            self.items[item_code] = new_quantity
            print("Quantity updated successfully.")
        else:
            print("Not enough stock available.")

    def calculate_subtotal(self, menu_items):
        subtotal = 0

        for item_code, quantity in self.items.items():
            if item_code in menu_items:
                subtotal += menu_items[item_code].price * quantity

        return subtotal

    def get_line_totals(self, menu_items):
        line_totals = {}

        for item_code, quantity in self.items.items():
            if item_code in menu_items:
                line_totals[item_code] = menu_items[item_code].price * quantity

        return line_totals

    def calculate_total(self, menu_items):
        subtotal = self.calculate_subtotal(menu_items)
        discount = self.__calculate_discount(subtotal)
        final_amount = subtotal - discount

        return discount, final_amount

    def confirm_order(self, menu_items):
        if self.confirmed:
            print("This order is already confirmed.")
            return False

        if len(self.items) == 0:
            print("The order is empty.")
            return False

        for item_code, quantity in self.items.items():
            if item_code not in menu_items:
                print("Item not found in menu.")
                return False

            if not menu_items[item_code].has_stock(quantity):
                print("Not enough stock available.")
                return False

        for item_code, quantity in self.items.items():
            item = menu_items[item_code]

            self.confirmed_items[item_code] = {
                "quantity": quantity,
                "price": item.price
            }

            item.reduce_stock(quantity)

        self.confirmed = True
        print("Order confirmed successfully.")
        return True


def sales_summary(confirmed_orders, menu_items):
    if len(confirmed_orders) == 0:
        print("No confirmed orders yet.")
        return

    total_revenue = 0
    units_sold = {}

    for item_code in menu_items:
        units_sold[item_code] = 0

    for order in confirmed_orders:
        if order.confirmed:
            for item_code in order.confirmed_items:
                item_record = order.confirmed_items[item_code]
                qty = item_record["quantity"]
                price = item_record["price"]

                line_total = qty * price
                total_revenue = total_revenue + line_total

                if item_code in units_sold:
                    units_sold[item_code] = units_sold[item_code] + qty
                else:
                    units_sold[item_code] = qty

    print("\n----- SALES SUMMARY -----")
    print("Total revenue: $" + str(round(total_revenue, 2)))

    print("\nUnits sold:")

    for item_code in units_sold:
        qty = units_sold[item_code]
        if item_code in menu_items:
            item_name = menu_items[item_code].name
        else:
            item_name = str(item_code)

        print(item_name + ": " + str(qty))


def save_data(menu_items, confirmed_orders, filename="cafeteria_data.txt"):
    with open(filename, "w") as file:
        file.write("[MENU]\n")

        for item_code, item in menu_items.items():
            file.write(
                str(item_code) + "|" +
                item.name + "|" +
                str(item.price) + "|" +
                str(item.quantity) + "\n"
            )

        file.write("[ORDERS]\n")

        for order in confirmed_orders:
            if order.confirmed:
                file.write("ORDER\n")

                for item_code, details in order.confirmed_items.items():
                    file.write(
                        str(item_code) + "|" +
                        str(details["quantity"]) + "|" +
                        str(details["price"]) + "\n"
                    )

    print("Data saved successfully.")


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


def main():
    menu_items = {
        101: MenuItem(101, "Sandwich", 5.0, 20),
        102: MenuItem(102, "Juice", 3.0, 15),
        103: MenuItem(103, "Salad", 7.0, 10),
        104: MenuItem(104, "Coffee", 2.0, 25)
    }

    confirmed_orders = []
    current_order = Order()

    while True:
        print("\n===== CAFETERIA ORDER MANAGER =====")
        print("1. View menu items")
        print("2. Add item to current order")
        print("3. Update item quantity")
        print("4. View current order")
        print("5. Confirm current order")
        print("6. View sales summary")
        print("7. Save data")
        print("8. Load data")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n----- MENU -----")

            for item_code, item in menu_items.items():
                print(
                    str(item_code) + " - " +
                    item.name +
                    " | Price: $" + str(round(item.price, 2)) +
                    " | Stock: " + str(item.quantity)
                )

        elif choice == "2":
            try:
                item_code = int(input("Enter item code: "))
                quantity = int(input("Enter quantity: "))

                if item_code in menu_items:
                    current_order.add_item(menu_items[item_code], quantity)
                else:
                    print("Item not found.")

            except ValueError:
                print("Please enter valid numbers.")

        elif choice == "3":
            try:
                item_code = int(input("Enter item code: "))
                new_quantity = int(input("Enter new quantity: "))

                current_order.update_quantity(
                    item_code, new_quantity, menu_items
                )

            except ValueError:
                print("Please enter valid numbers.")

        elif choice == "4":
            print("\n----- CURRENT ORDER -----")

            if len(current_order.items) == 0:
                print("Your order is empty.")

            else:
                line_totals = current_order.get_line_totals(menu_items)
                subtotal = 0

                for item_code, quantity in current_order.items.items():
                    if item_code in menu_items:
                        item = menu_items[item_code]
                        line_total = line_totals[item_code]
                        subtotal += line_total

                        print(
                            item.name +
                            " | Quantity: " + str(quantity) +
                            " | Subtotal: $" +
                            str(round(line_total, 2))
                        )

                discount = current_order.calculate_discount(subtotal)
                final_amount = subtotal - discount

                print("Subtotal: $" + str(round(subtotal, 2)))
                print("Discount: $" + str(round(discount, 2)))
                print("Final total: $" + str(round(final_amount, 2)))

        elif choice == "5":
            if current_order.confirm_order(menu_items):
                confirmed_orders.append(current_order)
                current_order = Order()

        elif choice == "6":
            sales_summary(confirmed_orders, menu_items)

        elif choice == "7":
            save_data(menu_items, confirmed_orders)

        elif choice == "8":
            menu_items, confirmed_orders = load_data()
            current_order = Order()

        elif choice == "9":
            print("Thank you for using the Cafeteria Order Manager.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()



        
