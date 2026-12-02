"""Command-line interface for the Best Buy store application."""

import products
import store


def list_products(store_obj: store.Store) -> None:
    """Display all active products in the store."""
    active_products = store_obj.get_all_products()
    print("------")
    for index, product in enumerate(active_products, start=1):
        print(f"{index}. ", end="")
        product.show()
    print("------")


def show_total_amount(store_obj: store.Store) -> None:
    """Display the total number of items available in the store."""
    total = store_obj.get_total_quantity()
    print(f"Total of {total} items in store")


def make_order(store_obj: store.Store) -> None:
    """Handle interactive order creation for the user."""
    active_products = store_obj.get_all_products()
    if not active_products:
        print("No active products available in store.")
        return

    list_products(store_obj)
    print("When you want to finish order, enter empty text.")

    shopping_list = []

    while True:
        product_choice = input("Which product # do you want? ").strip()
        quantity_choice = input("What amount do you want? ").strip()

        if product_choice == "" and quantity_choice == "":
            break

        try:
            product_idx = int(product_choice) - 1
            quantity = int(quantity_choice)

            if product_idx < 0 or product_idx >= len(active_products):
                print("Error adding product! Invalid product number.")
                continue

            selected_product = active_products[product_idx]
            shopping_list.append((selected_product, quantity))
            print("Product added to list!")
        except ValueError:
            print("Error adding product! Please enter valid numbers.")

    if shopping_list:
        try:
            total_cost = store_obj.order(shopping_list)
            print("********")
            print(f"Order made! Total payment: ${total_cost}")
        except ValueError as error:
            print(f"Order failed: {error}")


def start(store_obj: store.Store) -> None:
    """Start the interactive store menu loop."""
    while True:
        print("\n   Store Menu\n   ----------")
        print("1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")

        choice = input("Please choose a number: ").strip()

        if choice == "1":
            list_products(store_obj)
        elif choice == "2":
            show_total_amount(store_obj)
        elif choice == "3":
            make_order(store_obj)
        elif choice == "4":
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")


def main() -> None:
    """Initialize default inventory and start the store CLI."""
    product_list = [
        products.Product("MacBook Air M2", price=1450, quantity=100),
        products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        products.Product("Google Pixel 7", price=500, quantity=250),
    ]
    best_buy = store.Store(product_list)
    start(best_buy)


if __name__ == "__main__":
    main()