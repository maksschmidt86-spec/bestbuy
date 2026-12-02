"""Store module containing the Store class."""

import products


class Store:
    """Represents a store managing a collection of products."""

    def __init__(self, product_list=None):
        """Initialize the store with an optional list of products."""
        self.products = list(product_list) if product_list is not None else []

    def add_product(self, product):
        """Add a product to the store."""
        self.products.append(product)

    def remove_product(self, product):
        """Remove a product from the store if present."""
        if product in self.products:
            self.products.remove(product)

    def get_total_quantity(self) -> int:
        """Return the total quantity of all items in the store."""
        return sum(product.get_quantity() for product in self.products)

    def get_all_products(self) -> list[products.Product]:
        """Return all active products in the store."""
        return [product for product in self.products if product.is_active()]

    def order(self, shopping_list) -> float:
        """Process a list of (product, quantity) tuples and return total cost."""
        total_price = 0.0
        for product, quantity in shopping_list:
            total_price += product.buy(quantity)
        return float(total_price)


def main():
    """Run basic checks for the Store class."""
    initial_products = [
        products.Product("MacBook Air M2", price=1450, quantity=100),
        products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        products.Product("Google Pixel 7", price=500, quantity=250),
    ]

    best_buy = Store(initial_products)
    active_products = best_buy.get_all_products()
    print(best_buy.get_total_quantity())
    print(best_buy.order([(active_products[0], 1), (active_products[1], 2)]))


if __name__ == "__main__":
    main()