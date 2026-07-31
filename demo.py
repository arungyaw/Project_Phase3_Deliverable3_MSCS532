from product import Product
from optimized_inventory_manager import OptimizedInventoryManager


def main():
    # Create the optimized inventory manager for Phase 3.
    inventory = OptimizedInventoryManager()

    # Sample products used to demonstrate the system.
    products = [
        Product("SKU001", "Laptop Stand", "Electronics", 35.99, 8, 5),
        Product("SKU002", "Wireless Mouse", "Electronics", 24.99, 2, 5),
        Product("SKU003", "Notebook", "Office", 4.99, 25, 10),
        Product("SKU004", "Desk Lamp", "Office", 49.99, 3, 4),
        Product("SKU005", "USB Cable", "Electronics", 9.99, 1, 8),
    ]

    # Add all products to the inventory.
    for product in products:
        inventory.add_product(product)

    # Demonstrate SKU lookup.
    print("Search by SKU:")
    print(inventory.search_by_sku("SKU002"))

    # Demonstrate category search.
    print("\nSearch by category: Electronics")
    for product in inventory.search_by_category("Electronics"):
        print(product)

    # Demonstrate price-range search.
    print("\nSearch by price range: $10 to $40")
    for product in inventory.search_by_price_range(10, 40):
        print(product)

    # Run the same price range again to demonstrate cached search.
    print("\nRepeated price range search: $10 to $40")
    for product in inventory.search_by_price_range(10, 40):
        print(product)

    # Demonstrate restock priority.
    print("\nNext restock item:")
    print(inventory.get_next_restock_item())

    # Update one quantity to create a new restock priority.
    print("\nUpdate quantity for SKU001 to 1")
    inventory.update_quantity("SKU001", 1)

    # Show the next restock item after the update.
    print("Next restock item after update:")
    print(inventory.get_next_restock_item())

    # Demonstrate product deletion.
    print("\nDelete SKU003:")
    print(inventory.delete_product("SKU003"))

    # Confirm the deleted product no longer appears.
    print("Search deleted SKU003:")
    print(inventory.search_by_sku("SKU003"))


if __name__ == "__main__":
    main()