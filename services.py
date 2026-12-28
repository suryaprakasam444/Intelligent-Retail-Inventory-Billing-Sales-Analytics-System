from datetime import datetime

from models import Product

from exceptions import (
    DuplicateProductError,
    ProductMissingError,
    StockUnavailableError
)


class InventoryManager:

    def __init__(self, storage):

        self.storage = storage
        self.products = {}
        self.load_products()

    def load_products(self):

        records = self.storage.load_products()

        for item in records:

            product = Product(
                item["product_id"],
                item["name"],
                item["price"],
                item["quantity"],
                item["product_type"]
            )

            self.products[product.product_id] = product

    def save_products(self):

        records = []

        for product in self.products.values():

            records.append(product.to_dict())

        self.storage.save_products(records)

    
    def add_product(self, product):

        if product.product_id in self.products:

            raise DuplicateProductError("Product ID already exists.")

        self.products[product.product_id] = product

        self.save_products()


    def get_products(self):
        return list(self.products.values())


    def sell_product(self, product_id, quantity):

        if product_id not in self.products:
            raise ProductMissingError("Product not found.")

        product = self.products[product_id]

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        if quantity > product.quantity:
            raise StockUnavailableError("Not enough stock available.")

        unit_price = product.get_price()

        total = product.calculate_total(quantity)

        product.quantity -= quantity

        self.save_products()


        sale = {
            "sale_id": datetime.now().strftime("%Y%m%d%H%M%S%f"),
            "product_name": product.name,
            "quantity": quantity,
            "unit_price": round(unit_price, 2),
            "total": round(total, 2),
            "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        }

        self.storage.save_sale(sale)

        return sale


    def get_low_stock(self):

        low_stock = []

        for i in self.products.values():
            if i.quantity <= 5:
                low_stock.append(i)
        return low_stock


    def get_product_names(self):

        names = []

        for i in self.products.values():
            names.append(i.name)
        return names

    def get_stock_status(self):

        total_products = len(self.products)
        total_stock = 0

        for i in self.products.values():
            total_stock += i.quantity
        return total_products, total_stock


class SalesAnalytics:

    def __init__(self, storage):

        self.storage = storage

    def total_revenue(self):

        sales = self.storage.load_sales()
        total = 0
        for i in sales:
            total += i["total"]
        return total

    def recent_sales(self):

        sales = self.storage.load_sales()
        return sales[-5:]