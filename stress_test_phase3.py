from product import Product
from optimized_inventory_manager import OptimizedInventoryManager


def record(results, message):
    # Store and print each test result.
    results.append(message)
    print(message)


def run_stress_tests():
    # This file tests edge cases and larger input behavior.
    results = []
    inventory = OptimizedInventoryManager()

    # Add normal sample products first.
    inventory.add_product(Product("SKU001", "Laptop Stand", "Electronics", 35.99, 8, 5))
    inventory.add_product(Product("SKU002", "Wireless Mouse", "Electronics", 24.99, 2, 5))
    inventory.add_product(Product("SKU003", "Notebook", "Office", 4.99, 25, 10))

    # Test 1: Duplicate SKU should raise an error.
    try:
        inventory.add_product(Product("SKU001", "Duplicate Product", "Electronics", 99.99, 1, 1))
        raise AssertionError("Duplicate SKU was not rejected.")
    except ValueError:
        record(results, "Stress Test 1 Passed: Duplicate SKU was rejected.")

    # Test 2: Missing SKU should return None.
    assert inventory.search_by_sku("SKU999") is None
    record(results, "Stress Test 2 Passed: Missing SKU returned None.")

    # Test 3: Missing category should return an empty list.
    assert inventory.search_by_category("Furniture") == []
    record(results, "Stress Test 3 Passed: Missing category returned empty list.")

    # Test 4: Invalid price range should return an empty list.
    assert inventory.search_by_price_range(100, 10) == []
    record(results, "Stress Test 4 Passed: Invalid price range returned empty list.")

    # Test 5: Duplicate prices should both be found.
    inventory.add_product(Product("SKU004", "Desk Lamp", "Office", 24.99, 3, 4))
    price_results = inventory.search_by_price_range(24.99, 24.99)
    price_skus = sorted(product.sku for product in price_results)

    assert "SKU002" in price_skus
    assert "SKU004" in price_skus
    record(results, "Stress Test 5 Passed: Duplicate prices were handled correctly.")

    # Test 6: Reorder level of 0 should not crash the priority calculation.
    inventory.add_product(Product("SKU005", "Poster", "Office", 8.99, 5, 0))
    assert inventory.update_quantity("SKU005", 2) is True
    record(results, "Stress Test 6 Passed: Reorder level of 0 did not cause division error.")

    # Test 7: Negative quantity should raise an error.
    try:
        inventory.update_quantity("SKU002", -5)
        raise AssertionError("Negative quantity was not rejected.")
    except ValueError:
        record(results, "Stress Test 7 Passed: Negative quantity was rejected.")

    # Test 8: Delete product and confirm it is removed.
    assert inventory.delete_product("SKU003") is True
    assert inventory.search_by_sku("SKU003") is None
    record(results, "Stress Test 8 Passed: Product deletion worked correctly.")

    # Test 9: Add a larger number of products to check scaling.
    large_inventory = OptimizedInventoryManager()

    for number in range(1, 5001):
        sku = f"ITEM{number:05d}"
        category = "Electronics" if number % 2 == 0 else "Office"
        price = float((number % 200) + 1)
        quantity = number % 30
        reorder_level = 10

        large_inventory.add_product(
            Product(sku, f"Product {number}", category, price, quantity, reorder_level)
        )

    assert large_inventory.search_by_sku("ITEM02500") is not None
    assert len(large_inventory.search_by_category("Electronics")) == 2500
    assert len(large_inventory.search_by_price_range(10, 50)) > 0
    record(results, "Stress Test 9 Passed: Large dataset of 5,000 products worked correctly.")

    # Save all stress test results to a file for the report.
    with open("phase3_stress_test_results.txt", "w") as file:
        for result in results:
            file.write(result + "\n")


if __name__ == "__main__":
    run_stress_tests()