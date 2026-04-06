class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def update_price(self, new_price):
        self.price = new_price

    def sell(self, count):
        if count <= self.quantity:
            self.quantity -= count
            print(f"{count} ta {self.name} sotildi.")
        else:
            print("Yetarli mahsulot yo'q.")

    def restock(self, count):
        self.quantity += count

    def get_info(self):
        return f"{self.name} | {self.price} | {self.quantity}"


class Shop:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def show_products(self):
        print("\nMahsulotlar:")
        for p in self.products:
            print(p.get_info())

    def total_items(self):
        total = 0
        for p in self.products:
            total += p.quantity
        print("Jami mahsulot:", total)

    def find_product(self, name):
        for p in self.products:
            if p.name == name:
                return p
        return None


def run_shop():
    shop = Shop()

    p1 = Product("Telefon", 2000000, 5)
    p2 = Product("Laptop", 8000000, 3)
    p3 = Product("Mouse", 150000, 10)

    shop.add_product(p1)
    shop.add_product(p2)
    shop.add_product(p3)

    shop.show_products()

    product = shop.find_product("Telefon")

    if product:
        product.sell(2)
        product.restock(1)

    shop.total_items()
    shop.show_products()


run_shop()
