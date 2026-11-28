class MenuItem:
    # Part 1: Create the MenuItem class
    def __init__(self, item_code, name, price, quantity):
        self.item_code = item_code
        self.name = name
        self.price = price
        self.quantity = quantity


class Order:
    # Part 2: Create the Order class
    def __init__(self):
        self.items = {}
        self.confirmed = False
        self.confirmed_items = {}

    # Part 3: Add an item to the order
    def add_item(self, item, quantity):
        if self.confirmed:
            print("Order already confirmed.")
            return
        if quantity <= 0:
            print("Qunatity must be positive.")
            return 

        if item.item_code in self.items:
            self.items[item.item_code] += quantity
        else:
            self.items[item.item_code] = quantity

    # Part 4: Update an item's quantity
    def update_quantity(self, item_code, new_quantity):
        if self.confirmed:
             print("Order already confirmed.")
        elif new_quantity <= 0:
            print("Quantity must be positive.")
        elif item_code in self.items:
            self.items[item_code] = new_quantity
        else:
            print("Item not found in order.")

    # Part 5: Calculate subtotal
    def calculate_subtotal(self, menu_items):
        subtotal = 0

        for item_code in self.items:
            quantity = self.items[item_code]
            item = menu_items[item_code]

            line_total = item.price * quantity
            subtotal += line_total

        return subtotal

    # Part 6: Calculate discount and final amount
    def calculate_total(self, menu_items):
        subtotal = self.calculate_subtotal(menu_items)

        if subtotal >= 50:
            discount = subtotal * 0.10
        else:
            discount = 0

        final_amount = subtotal - discount

        return discount, final_amount

    # Part 7: Confirm the order
    def confirm_order(self, menu_items):

        if self.confirmed:
            print("Order already confirmed.")
            return False
        if not self.items:
            print ("Cannot confirm an empty order.")
            return False


        # First loop: Check availability
        for item_code in self.items:
            quantity = self.items[item_code]
            item = menu_items[item_code]

            if quantity > item.quantity:
                print("Not enough stock for", item.name)
                return False

        # Second loop: Save prices and reduce stock
        for item_code in self.items:
            quantity = self.items[item_code]
            item = menu_items[item_code]

            self.confirmed_items[item_code] = {
                "quantity": quantity,
                "price": item.price
            }

            item.quantity -= quantity

        self.confirmed = True
        print("Order confirmed successfully!")
        return True

    # Part 10: Calculate confirmed order total
    def calculate_confirmed_total(self):

        subtotal = 0

        for item_code in self.confirmed_items:
            quantity = self.confirmed_items[item_code]["quantity"]
            price = self.confirmed_items[item_code]["price"]

            subtotal += quantity * price

        if subtotal >= 50:
            discount = subtotal * 0.10
        else:
            discount = 0

        final_amount = subtotal - discount

        return final_amount


# Part 11: Sales summary
def sales_summary(confirmed_orders, menu_items):

    total_revenue = 0
    units_sold = {}

    for item_code in menu_items:
        units_sold[item_code] = 0

    for order in confirmed_orders:

        total_revenue += order.calculate_confirmed_total()

        for item_code in order.confirmed_items:
            quantity = order.confirmed_items[item_code]["quantity"]

            units_sold[item_code] += quantity

    print("Total revenue:", total_revenue)

    print("Units sold:")

    for item_code in units_sold:
        print(menu_items[item_code].name, ":", units_sold[item_code])


# MAIN PROGRAM

# Create MenuItem objects
item1 = MenuItem(101, "Sandwich", 5.0, 20)
item2 = MenuItem(102, "Juice", 3.0, 15)

# Store menu items in a dictionary
menu_items = {
    101: item1,
    102: item2
}

# Create a list for confirmed orders
confirmed_orders = []

# Create an Order object
order1 = Order()

# Add items
order1.add_item(item1, 2)
order1.add_item(item2, 3)

# Update quantity
order1.update_quantity(101, 5)

# Calculate subtotal
subtotal = order1.calculate_subtotal(menu_items)
print("Order:", order1.items)
print("Subtotal:", subtotal)

# Calculate discount and final amount
discount, final_amount = order1.calculate_total(menu_items)

print("Discount:", discount)
print("Final amount:", final_amount)

# Confirm order
result = order1.confirm_order(menu_items)

if result:
    confirmed_orders.append(order1)

# Display remaining stock
print("Sandwich stock:", item1.quantity)
print("Juice stock:", item2.quantity)

order2 = Order()

order2.add_item(item2, 2)
order2.add_item(item1, 30)

result = order2.confirm_order(menu_items)

if result:
    confirmed_orders.append(order2)

print("Sandwich stock:", item1.quantity)
print("Juice stock:", item2.quantity)


order3 = Order()

order3.add_item(item1, 10)
order3.add_item(item2, 2)

subtotal = order3.calculate_subtotal(menu_items)
print("Subtotal:", subtotal)

discount, final_amount = order3.calculate_total(menu_items)

print("Discount:", discount)
print("Final amount:", final_amount)

result = order3.confirm_order(menu_items)

if result:
    confirmed_orders.append(order3)
item1.price = 7.0

print("Order 1 original total:", order1.calculate_confirmed_total())
print("Order 3 original total:", order3.calcul
