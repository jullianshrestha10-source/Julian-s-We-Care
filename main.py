from read import read_products  # Import function to read product list
from operations import sell_product, buy_product  # Import functions for selling and buying products

def display_products(products):
    print("\n--------------------------- Product List -------------------------------")  # Display header
    print("ID" + " " * 3 + "Name" + " " * 16 + "Brand" + " " * 10 + "Quantity" + " " * 4 + "Cost Price" + " " * 2 + "Country")
    print("-" * 72)  # Formatting for product list table

    for p in products:
        print(p[0] + " " * (5 - len(str(p[0]))) +  # Adjust spacing for ID
              p[1] + " " * (20 - len(p[1])) +  # Adjust spacing for Name
              p[2] + " " * (15 - len(p[2])) +  # Adjust spacing for Brand
              p[3] + " " * (12 - len(p[3])) +  # Adjust spacing for Quantity
              p[4] + " " * (12 - len(p[4])) +  # Adjust spacing for Cost Price
              p[5])  # Country remains as is
    print("-" * 72)  # Formatting footer

def main_menu():
    while True:
        print("\n==== Julian's We Care ====")  # Display main menu header
        print("1 - Display Products")
        print("2 - Sell Products")
        print("3 - Buy Products")
        print("4 - Exit")

        choice = input("Choose an option (1-4): ")  # Get user choice
        product_list = read_products()  # Load product list

        if choice == "1":
            display_products(product_list)  # Show available products
        elif choice == "2":
            sell_product(product_list)  # Process selling function
        elif choice == "3":
            buy_product(product_list)  # Process buying function
        elif choice == "4":
            print("Exiting program.")  # Exit the application
            break

main_menu()  # Start the program execution
