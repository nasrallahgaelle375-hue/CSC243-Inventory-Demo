class MenuItem:
    def _init_(self, item_code, name, price, quantity):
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
