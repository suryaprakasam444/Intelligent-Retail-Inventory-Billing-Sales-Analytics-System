import os
import json
import gzip


class FileStorage:

    def __init__(self):

        os.makedirs("data", exist_ok=True)
        os.makedirs("backups", exist_ok=True)

        self.products_file = "data/products.json"
        self.sales_file = "data/sales.jsonl"

        if not os.path.exists(self.products_file):

            with open(self.products_file, "w") as file:
                json.dump([], file)

        if not os.path.exists(self.sales_file):

            open(self.sales_file, "w").close()


    def save_products(self, products):

        with open(self.products_file, "w") as file:

            json.dump(products, file, indent=4)


    def load_products(self):

        with open(self.products_file, "r") as file:

            return json.load(file)

    def save_sale(self, sale):

        with open(self.sales_file, "a") as file:

            file.write(json.dumps(sale) + "\n")

    def load_sales(self):

        sales = []

        with open(self.sales_file, "r") as file:

            for i in file:

                if i.strip():

                    try:
                        sales.append(json.loads(i))

                    except json.JSONDecodeError:
                        continue

        return sales


    def create_backup(self):

        with open(self.sales_file, "rt") as source:

            with gzip.open(
                "backups/sales_backup.jsonl.gz",
                "wt"
            ) as backup:

                backup.write(source.read())

        return "backups/sales_backup.jsonl.gz"