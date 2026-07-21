import datetime  # Ensure timestamps can be used
from write import update_inventory, save_invoice

def generate_invoice(product, quantity, is_sell_invoice):
    customer_name = input("Enter customer name: ")

    try:
        unit_price = float(product[4])  # Correct index for Cost Price
        if unit_price <= 0:
            print("Error: Invalid cost price.")
            return
    except ValueError:
        print("Error: Cost price must be a valid number.")
        return

    if is_sell_invoice:
        unit_price *= 2  # Double cost price only for selling

    total_cost = round(unit_price * quantity, 2)
    free_items = quantity // 3 if is_sell_invoice else 0  # Free items only for selling

    current_time = datetime.datetime.now()  
    invoice_data = "\n--- Invoice ---\n"
    invoice_data += "Date & Time: " + str(current_time) + "\n"  # Converts datetime object to a string
    invoice_data += "Customer: " + customer_name + "\n"
    invoice_data += "ID   Name                Brand          Qty      " + ("Free      " if is_sell_invoice else "") + "Unit Price  Total\n"
    invoice_data += "-" * 80 + "\n"
    invoice_data += product[0] + " " * (5 - len(product[0])) + \
                    product[1] + " " * (20 - len(product[1])) + \
                    product[2] + " " * (15 - len(product[2])) + \
                    str(quantity) + " " * (10 - len(str(quantity))) + \
                    (str(free_items) + " " * (10 - len(str(free_items))) if is_sell_invoice else "") + \
                    str(unit_price) + " " * (12 - len(str(unit_price))) + \
                    str(total_cost) + "\n"
    invoice_data += "-" * 80 + "\n"

    print(invoice_data)
    save_invoice(invoice_data)  # Save invoice in a new file


def sell_product(products):
    while True:
        try:
            product_id = int(input("Enter product ID to sell: "))
            if product_id <= 0:
                print("Error: Product ID must be a positive number.")
                continue

            quantity_to_sell = int(input("Enter quantity to sell: "))
            if quantity_to_sell <= 0:
                print("Error: Quantity must be a positive number.")
                continue

        except ValueError:
            print("Error: Input must be a valid positive number.")
            continue

        found_product = False

        for product in products:
            if str(product[0]) == str(product_id):
                found_product = True
                current_quantity = int(product[3])
                total_items = quantity_to_sell + (quantity_to_sell // 3)

                if total_items > current_quantity:
                    print("Error: Not enough stock available.")
                    return

                product[3] = str(current_quantity - total_items)

                print("Successfully sold " + str(quantity_to_sell) + " units of " + product[1] + ".")
                print("You got " + str(quantity_to_sell // 3) + " extra units for free!")

                generate_invoice(product, quantity_to_sell, True)
                update_inventory(products)
                break

        if not found_product:
            print("Error: Product ID not found. Please enter a valid product ID.")
            continue

        sell_again = input("Do you want to sell more items? (yes/no): ").lower()
        if sell_again != "yes":
            return


def buy_product(products):
    while True:
        try:
            product_id = int(input("Enter product ID to restock: "))
            if product_id <= 0:
                print("Error: Product ID must be a positive number.")
                continue

            quantity_to_add = int(input("Enter quantity to add: "))
            if quantity_to_add <= 0:
                print("Error: Quantity must be a positive number.")
                continue

        except ValueError:
            print("Error: Input must be a valid positive number.")
            continue

        found_product = False

        for product in products:
            if str(product[0]) == str(product_id):
                found_product = True
                current_quantity = int(product[3])
                product[3] = str(current_quantity + quantity_to_add)

                print("Successfully added " + str(quantity_to_add) + " units to " + product[1] + ".")
                generate_invoice(product, quantity_to_add, False)
                update_inventory(products)
                break

        if not found_product:
            print("Error: Product ID not found.")
            add_new = input("Do you want to add a new product? (yes/no): ").lower()

            if add_new == "yes":
                product_name = input("Enter product name: ")
                brand = input("Enter brand: ")

                try:
                    cost_price = int(input("Enter cost price: "))
                    if cost_price <= 0:
                        print("Error: Cost price must be a positive number.")
                        continue

                except ValueError:
                    print("Error: Cost price must be a valid number.")
                    continue

                country = input("Enter country of origin: ")

                new_product = [str(len(products) + 1), product_name, brand, str(quantity_to_add), str(cost_price), country]
                products.append(new_product)

                print("New product added successfully: " + product_name)
                update_inventory(products)

                generate_invoice(new_product, quantity_to_add, False) 

            else:
                return

        buy_again = input("Do you want to buy more items? (yes/no): ").lower()
        if buy_again != "yes":
            return
