# Cafeteria Order Manager (`CSC243-Inventory-Demo`)

A Python 3 console program using "MenuItem" and "Order" classes to manage cafeteria menu items, active orders, subtotals and 10% discounts (at 50 or more), confirmed orders, sales summaries, and saving/loading data from a file.

## How to Run

1. Make sure Python 3 is installed.
2. Open the project folder containing `project.py` (and any saved data file).
3. Run `project.py` in Python:

python project.py


4. Enter a number from `1` to `9` to pick an action from the menu. After each action finishes, you return to the menu until you choose `9` to exit.

## Menu Choices

- **1 — Add item to current order**: Add a menu item and quantity to the current order after checking availability and valid input.
- **2 — Update item quantity in current order**: Change the quantity of an item in the current order (or remove/handle it cleanly per program rules) after checking input.
- **3 — View current order**: Show the items currently in the order.
- **4 — Calculate subtotal and discount**: Calculate each line total and the subtotal, apply a 10%*discount when the subtotal is 50 or more (no discount below 50; 0 when empty), and show the subtotal, discount, and final total.
- **5 — Confirm current order**: Confirm the current order, update records as designed, and start a new current order.
- **6 — View confirmed orders and sales summary**: Show confirmed orders and the total sales summary across confirmed items and quantities.
- **7 — Save cafeteria data to file**: Save menu items, stock quantities, and confirmed orders to a file.
- **8 — Load cafeteria data from file**: Load saved menu items, stock quantities, and confirmed orders back into the program, or show a clear message if the file is missing or invalid.
- **9 — Exit**: Close the program cleanly.

## How to Test

Run `python project.py` and check both normal and invalid/edge cases so rejected inputs do not change saved or active data:

- **Normal cases**: Add valid items with positive quantities, view the current order, confirm an order, check confirmed orders and the sales summary, save data, and load it back.
- **50 discount boundary**: Test a subtotal below `50` (no discount) and a subtotal equal to or above "50" (10% discount applied).
- **Empty states**: Test subtotal/discount and order/summary views when the current order or confirmed orders list is empty.
- **Invalid inputs**: Test invalid menu choices (letters or wrong numbers), zero or negative quantities, unknown IDs/items, or duplicate IDs if applicable, and verify a clear error message appears without changing existing data.
- **Missing or invalid file**: Try loading when the file does not exist or is invalid, and verify it shows a message instead of crashing.

## Team Contributions

- **Gaelle Nasrallah**: Worked on **Add item to current order**, **Calculate subtotal and discount** (10% discount at 50 or more), and **Save cafeteria data to file / Load cafeteria data from file**, along with GitHub issues, the project board, and the "feature-order-discount" branch and pull request #9.
- **Realine El Hachem**: Worked on **View confirmed orders and sales summary** and **testing**, as well as repository setup.
