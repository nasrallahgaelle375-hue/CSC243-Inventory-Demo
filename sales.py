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
