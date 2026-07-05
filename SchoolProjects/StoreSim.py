# ─────────────────────────────────────────────────────────────
# SDE Store Inventory
#
# This file grows across SDE lessons 11–13 and is polished in L14.
#   L11  OOP Intro + Product class  — define Product (name, price,
#                                     quantity) with __init__ + __str__
#   L12  Store CRUD basics          — add / list / update / remove
#                                     products in an inventory dict
#   L13  Error handling + features  — try/except, validation,
#                                     low-stock alerts, etc.
#   L14  Polish & Stretch           — new fields, sorting, search,
#                                     total value, file save/load
#
# Save often — your work persists between lessons.
# ─────────────────────────────────────────────────────────────

import random

class Product:
    def __init__(self, product_type, price, quantity):
        self.product_type = product_type
        self.price = price
        self.quantity = quantity
        self.id = random.randint(1000, 5000)
    def features(self):
        return {"id": self.prod_Id, "product_type": self.product_type, "price": self.price, "quantity": self.quantity}
    def add_product(self):
        pass
    def remove_product(self):
        pass
    def view_inventory(self):
        pass

def display_menu():
    print('1. View Inventory\n'
          '2. Add Product\n'
          '3. Remove Product\n'
          '4. Exit')

def user_selection():
    display_menu()
    user_choice = int(input('Choose: '))
    if user_choice == 1:
        return True
    elif user_choice == 2:
        return True
    elif user_choice == 3:
        return True
    elif user_choice == 4:
        return False


inventory = {}

# TODO (L12): add functions to add, list, update, and remove products.


print("Store inventory ready.")
tomato_soup = Product("Tomato Soup", 5, 15)
bread = Product("Bread", 5, 10)
print(tomato_soup.product_type)

program_loop = True
while program_loop:
    program_loop = user_selection()