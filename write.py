def update_inventory(products):
    # Open the products.txt file in write mode to update inventory
    with open("products.txt", "w") as file:
        for product in products:
            # Extract product details (excluding product ID) and format as a CSV string
            product_data = product[1] + "," + product[2] + "," + product[3] + "," + product[4] + "," + product[5]  # Skip ID
            file.write(product_data + "\n")  # Write formatted product data to the file

def save_invoice(invoice_data):
    # Open the invoices.txt file in append mode to store new invoices
    with open("invoices.txt", "a") as file:
        file.write(invoice_data + "\n")  # Append the new invoice entry to the file
