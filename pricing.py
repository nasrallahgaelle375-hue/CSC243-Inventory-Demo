def __calculate_discount(self, subtotal):
        if subtotal >= 50:
            return subtotal * 0.10
        else:
            return 0

    def calculate_discount(self, subtotal):
        return self.__calculate_discount(subtotal)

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
