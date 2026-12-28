from datetime import datetime
from models import Product
from exceptions import (
    DuplicateProductError,
    ProductMissingError,
    StockUnavailableError
)
from storage import FileStorage
from services import InventoryManager, SalesAnalytics


def display_menu():

    print("\n========== RETAIL MANAGEMENT SYSTEM ==========")

    print("1. Add Standard Product")
    print("2. Add Physical Product")
    print("3. Add Digital Product")
    print("4. View All Products")
    print("5. Sell Product and Generate Bill")
    print("6. View Low Stock Products")
    print("7. View Product Names")
    print("8. View Stock Status")
    print("9. View Total Sales Revenue")
    print("10. View Recent Sales")
    print("11. Create Sales Backup")
    print("0. Exit")

    print("==============================================")


def add_product(inventory, product_type):

    product_id = input("Enter Product ID: ")

    name = input("Enter Product Name: ")

    price = float(input("Enter Price: "))

    quantity = int(input("Enter Stock Quantity: "))

    if not product_id.strip() or not name.strip():
        raise ValueError("Product ID and name cannot be empty.")

    if price <= 0 or quantity < 0:
        raise ValueError("Invalid price or stock quantity.")

    product = Product(
        product_id,
        name,
        price,
        quantity,
        product_type
    )

    inventory.add_product(product)
    print("\nProduct added successfully!")


def view_products(inventory):

    products = inventory.get_products()

    if not products:

        print("\nNo products available.")
        return

    print("\nID\tNAME\t\tTYPE\t\tPRICE\tSTOCK")

    print("-" * 65)

    for i in products:

        print(
            i.product_id,
            "\t",
            i.name,
            "\t",
            i.product_type,
            "\t",
            i.get_price(),
            "\t",
            i.quantity
        )


def generate_bill(sale):

    print("\n========== CUSTOMER BILL ==========")

    print("Sale ID:", sale["sale_id"])

    print("Date:", sale["date"])

    print("Product:", sale["product_name"])

    print("Quantity:", sale["quantity"])

    print("Unit Price: ₹", sale["unit_price"])

    print("-----------------------------------")

    print("Total Amount: ₹", sale["total"])

    print("===================================")


def main():

    storage = FileStorage()

    inventory = InventoryManager(storage)

    analytics = SalesAnalytics(storage)

    while True:

        display_menu()

        choice = input("Enter your choice: ")

        try:

            if choice == "1":

                add_product(inventory, "standard")

            elif choice == "2":

                add_product(inventory, "physical")

            elif choice == "3":

                add_product(inventory, "digital")

            elif choice == "4":

                view_products(inventory)

            elif choice == "5":

                product_id = input("Enter Product ID: ")
                quantity = int(input("Enter Quantity: "))
                sale = inventory.sell_product(
                    product_id,
                    quantity
                )

                generate_bill(sale)

            elif choice == "6":

                products = inventory.get_low_stock()

                print("\nLOW STOCK PRODUCTS")

                if not products:
                    print("No low-stock products.")

                else:
                    for product in products:
                        print(product.name, "-", product.quantity)

            elif choice == "7":

                names = inventory.get_product_names()
                print("\nPRODUCT NAMES")

                for name in names:
                    print(name)

            elif choice == "8":

                total_products, total_stock = inventory.get_stock_status()

                print("\nSTOCK STATUS")
                print("Total Products:", total_products)
                print("Total Units Available:", total_stock)

            elif choice == "9":

                revenue = analytics.total_revenue()
                print("\nTotal Sales Revenue: ₹", revenue)

            elif choice == "10":

                sales = analytics.recent_sales()
                print("\nRECENT SALES")

                if not sales:
                    print("No sales recorded.")

                for i in reversed(sales):
                    print(
                        i["date"],
                        "|",
                        i["product_name"],
                        "| Quantity:",
                        i["quantity"],
                        "| Total: ₹",
                        i["total"]
                    )

            elif choice == "11":

                backup = storage.create_backup()
                print("\nBackup created successfully!")
                print("Location:", backup)

            elif choice == "0":

                print("\nThank you for using the application!")
                break

            else:
                print("\nInvalid choice. Please try again.")

        except (
            ValueError,
            DuplicateProductError,
            ProductMissingError,
            StockUnavailableError
        ) as error:
            
            print("\nError:", error)

        except OSError as error:
            print("\nFile error:", error)


if __name__ == "__main__":
    main()