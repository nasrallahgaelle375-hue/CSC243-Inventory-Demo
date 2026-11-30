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
