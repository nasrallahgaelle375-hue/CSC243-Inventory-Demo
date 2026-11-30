class Order:
    def __init__(self):
        self.items = {}
        self.confirmed = False
        self.confirmed_items = {}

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
