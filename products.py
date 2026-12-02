class Product:
    def __init__(self, name, price, quantity):
        if not isinstance(name, str) or not name.strip():
            raise TypeError("Product name cannot be empty")
        if price < 0:
            raise TypeError("Product price cannot be negative")
        if quantity < 0:
            raise TypeError("Product quantity cannot be negative")

        self.name = name
        self.price = float(price)
        self.quantity = int(quantity)
        self.active = True

    def get_quantity(self, quantity):
        if quantity < 0:
            raise TypeError("Product quantity cannot be negative")
        self.quantity = int(quantity)
        if self.quantity == 0:
            self.deactivate()

    def set_quantity(self, quantity):
        if quantity < 0:
            raise ValueError("Menge darf nicht negativ sein.")
        self.quantity = int(quantity)
        if self.quantity == 0:
            self.deactivate()

    def is_active(self) -> bool:
        return self.active

    def deactivate(self):
        self.active = False

    def show(self):
        print(f"{self.name}, Price: {self.price}, Quantity: {self.quantity}")

    def buy(self, quantity) -> float:
        if not self.active:
            raise Exception("Product is not active")
        if quantity <= 0:
            raise ValueError("Purchase quantity must be greater than 0")
        if quantity > self.quantity:
            raise ValueError("Not enough stock in stock")

        total_price =float(quantity * self.price)
        self.quantity -= int(quantity)
        if self.quantity == 0:
            self.deactivate()
        return total_price

def main():
    bose =Product("Bose QuietComfort Earbuds", price=250, quantity=500)
    mac = Product("MacBook Air M2", price=1450, quantity=100)

    print(bose.buy(50))
    print(mac.buy(100))
    print(mac.is_active())

    bose.show()
    mac.show()

    bose.set_quantity(1000)
    bose.show()

if __name__ == "__main__":
    main()