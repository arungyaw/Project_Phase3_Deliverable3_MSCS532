import heapq
from avl_tree import AVLTree


class InventoryManager:
    def __init__(self):
        # This is the Phase 2 proof-of-concept manager.
        # It is kept as the baseline so Phase 3 can compare against it.

        self.products = {}          # Hash table: SKU -> Product
        self.category_index = {}    # Category -> set of SKUs
        self.restock_heap = []      # Min-heap for restocking priority
        self.price_tree = AVLTree() # AVL tree for price-range search

    def _restock_priority(self, product):
        # Lower value means the product needs restocking sooner.
        if product.reorder_level <= 0:
            return float("inf")

        return product.quantity / product.reorder_level

    def add_product(self, product):
        # Do not allow duplicate SKUs.
        if product.sku in self.products:
            raise ValueError("Product with this SKU already exists.")

        # Add product to the main hash table.
        self.products[product.sku] = product

        # Create category set if this category does not exist yet.
        if product.category not in self.category_index:
            self.category_index[product.category] = set()

        # Add SKU to category index.
        self.category_index[product.category].add(product.sku)

        # Add price and SKU to AVL tree for price-range search.
        self.price_tree.insert(product.price, product.sku)

        # Add product to heap using restock priority.
        priority = self._restock_priority(product)
        heapq.heappush(self.restock_heap, (priority, product.sku))

    def search_by_sku(self, sku):
        # Search directly by SKU.
        return self.products.get(sku)

    def search_by_category(self, category):
        # Get SKUs from category index.
        sku_set = self.category_index.get(category, set())

        # Return full product objects.
        return [self.products[sku] for sku in sorted(sku_set)]

    def search_by_price_range(self, low, high):
        # Invalid range should return empty result instead of crashing.
        if low > high:
            return []

        # Search AVL tree for matching SKUs.
        sku_list = self.price_tree.range_search(low, high)

        # Return full product objects.
        return [self.products[sku] for sku in sorted(sku_list)]

    def update_quantity(self, sku, new_quantity):
        # Find product before updating.
        product = self.products.get(sku)

        if product is None:
            return False

        # Update quantity.
        product.quantity = new_quantity

        # Push updated priority to heap.
        # Old heap entries are skipped later.
        priority = self._restock_priority(product)
        heapq.heappush(self.restock_heap, (priority, sku))

        return True

    def get_next_restock_item(self):
        # Remove heap entries until a valid restock product is found.
        while self.restock_heap:
            priority, sku = heapq.heappop(self.restock_heap)
            product = self.products.get(sku)

            if product is None:
                continue

            current_priority = self._restock_priority(product)

            # Skip outdated heap entries.
            if priority != current_priority:
                continue

            if product.quantity <= product.reorder_level:
                return product

        return None