class Product:

    def __init__(self, product_id, name, price, quantity, product_type):

        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity
        self.product_type = product_type

    def get_price(self):

        if self.product_type == "physical":
            return self.price + 20

        elif self.product_type == "digital":
            return self.price * 0.90

        else:
            return self.price

    def calculate_total(self, quantity):

        return self.get_price() * quantity

    def to_dict(self):

        return {
            "product_id": self.product_id,
            "name": self.name,
            "price": self.price,
            "quantity": self.quantity,
            "product_type": self.product_type
        }