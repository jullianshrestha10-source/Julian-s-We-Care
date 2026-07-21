def read_products():
    products = []  # List to store product details
    
    try:
        with open("products.txt", "r") as file:  # Open the product file for reading
            product_id = 1  # Start ID from 1
            for line in file:
                if not line:  # Skip blank lines
                    continue  

                parts = line.split(",")  # Split the line into product attributes
                
                if len(parts) == 5:  # Ensure only complete product entries are added
                    product_with_id = [str(product_id)] + parts  # Assign ID dynamically
                    products.append(product_with_id)
                    product_id += 1  # Increment ID for next product
    
    except FileNotFoundError:  # Handle missing file error
        print("Error: The file 'products.txt' was not found.")
    
    return products  # Return the list of products with dynamically generated IDs
