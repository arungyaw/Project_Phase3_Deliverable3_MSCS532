import heapq
from avl_tree import AVLTree


class OptimizedInventoryManager:
    def __init__(self):
        # This is the Phase 3 optimized manager.
        # It keeps the same main structures but adds caching and heap versioning.

        self.products = {}          # Main hash table: SKU -> Product
        self.category_index = {}    # Category -> set of SKUs
        self.restock_heap = []      # Min-heap for restocking priority
        self.price_tree = AVLTree() # AVL tree for price-range searching

        # Each SKU has a version number.
        # This helps us skip old heap entries after quantity updates.
        self.stock_versions = {}

        # Cache for repeated price-range searches.
        # Key is (low, high), and value is a list of SKUs.
        self.price_range_cache = {}

    def _clear_price_cache(self):
        # Any change to product prices or inventory can make cached price results old.
        # So this method clears the cache after insert, delete, or price update.
        self.price_range_cache.clear()

    def _restock_priority(self, product):
        # Lower value means the product needs restocking sooner.
        # Example: quantity 1 and reorder level 8 gives 0.125.
        if product.reorder_level <= 0:
            return float("inf")

        return product.quantity / product.reorder_level

    def add_product(self, product):
        # SKU must be unique in the inventory.
        if product.sku in self.products:
            raise ValueError("Product with this SKU already exists.")

        # Store the product in the main hash table.
        self.products[product.sku] = product

        # Add product to category index.
        if product.category not in self.category_index:
            self.category_index[product.category] = set()

        self.category_index[product.category].add(product.sku)

        # Add product to price tree.
        self.price_tree.insert(product.price, product.sku)

        # Start version number for this product.
        self.stock_versions[product.sku] = 1

        # Add restock priority to heap with version number.
        priority = self._restock_priority(product)
        heapq.heappush(self.restock_heap, (priority, self.stock_versions[product.sku], product.sku))

        # New product changes price search results, so clear cache.
        self._clear_price_cache()

    def delete_product(self, sku):
        # Remove a product from all important structures.
        product = self.products.get(sku)

        # If the product does not exist, return False.
        if product is None:
            return False

        # Remove from main hash table.
        del self.products[sku]

        # Remove from category index.
        if product.category in self.category_index:
            self.category_index[product.category].discard(sku)

            # If a category becomes empty, remove it to save space.
            if not self.category_index[product.category]:
                del self.category_index[product.category]

        # Remove from AVL price tree.
        self.price_tree.remove(product.price, sku)

        # Increase version so old heap entries become invalid.
        self.stock_versions[sku] = self.stock_versions.get(sku, 0) + 1

        # Clear cached price searches.
        self._clear_price_cache()

        return True

    def search_by_sku(self, sku):
        # Direct hash table lookup by SKU.
        return self.products.get(sku)

    def search_by_category(self, category):
        # Return products in a category using the category index.
        sku_set = self.category_index.get(category, set())
        return [self.products[sku] for sku in sorted(sku_set)]

    def search_by_price_range(self, low, high):
        # Invalid range should return an empty list.
        if low > high:
            return []

        # Use rounded values so cache keys stay consistent.
        cache_key = (round(low, 2), round(high, 2))

        # If this range was already searched, return cached results.
        if cache_key in self.price_range_cache:
            cached_skus = self.price_range_cache[cache_key]
            return [self.products[sku] for sku in cached_skus if sku in self.products]

        # If the range is not cached, search the AVL tree.
        sku_list = self.price_tree.range_search(low, high)
        sorted_skus = sorted(sku_list)

        # Save matching SKUs in cache for repeated searches.
        self.price_range_cache[cache_key] = sorted_skus

        return [self.products[sku] for sku in sorted_skus if sku in self.products]

    def update_quantity(self, sku, new_quantity):
        # Find product before updating quantity.
        product = self.products.get(sku)

        if product is None:
            return False

        # Quantity should not be negative.
        if new_quantity < 0:
            raise ValueError("Quantity cannot be negative.")

        # Update the product quantity.
        product.quantity = new_quantity

        # Increase the version so old heap entries become outdated.
        self.stock_versions[sku] = self.stock_versions.get(sku, 0) + 1

        # Push updated priority with the new version.
        priority = self._restock_priority(product)
        heapq.heappush(self.restock_heap, (priority, self.stock_versions[sku], sku))

        return True

    def update_price(self, sku, new_price):
        # Find product before updating price.
        product = self.products.get(sku)

        if product is None:
            return False

        # Price should not be negative.
        if new_price < 0:
            raise ValueError("Price cannot be negative.")

        # Remove old price entry from AVL tree.
        old_price = product.price
        self.price_tree.remove(old_price, sku)

        # Update price in the product object.
        product.price = new_price

        # Insert new price entry into AVL tree.
        self.price_tree.insert(new_price, sku)

        # Price changed, so cached price searches are no longer safe.
        self._clear_price_cache()

        return True

    def get_next_restock_item(self):
        # Keep popping from the heap until a valid restock product is found.
        while self.restock_heap:
            priority, version, sku = heapq.heappop(self.restock_heap)

            # Get the current product.
            product = self.products.get(sku)

            # If product was deleted, skip this heap entry.
            if product is None:
                continue

            # If the version does not match, this heap entry is old.
            if version != self.stock_versions.get(sku):
                continue

            # Return product only if it is at or below reorder level.
            if product.quantity <= product.reorder_level:
                return product

        return None