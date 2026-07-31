class AVLNode:
    def __init__(self, price, sku):
        # Each AVL node stores a price as the main key.
        # A set of SKUs is used because multiple products can have the same price.
        self.price = price
        self.skus = {sku}

        # These are the left and right child nodes.
        self.left = None
        self.right = None

        # Height is needed to keep the AVL tree balanced.
        self.height = 1


class AVLTree:
    def __init__(self):
        # The tree starts empty, so the root is None.
        self.root = None

    def get_height(self, node):
        # Empty nodes have height 0.
        if node is None:
            return 0

        return node.height

    def get_balance(self, node):
        # Balance factor shows whether the node is left-heavy or right-heavy.
        if node is None:
            return 0

        return self.get_height(node.left) - self.get_height(node.right)

    def rotate_right(self, y):
        # Right rotation fixes a left-heavy imbalance.
        x = y.left
        temp = x.right

        # Move x above y.
        x.right = y
        y.left = temp

        # Update heights after the rotation.
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))

        return x

    def rotate_left(self, x):
        # Left rotation fixes a right-heavy imbalance.
        y = x.right
        temp = y.left

        # Move y above x.
        y.left = x
        x.right = temp

        # Update heights after the rotation.
        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))

        return y

    def insert(self, price, sku):
        # Public insert method.
        # The root is updated because AVL rotations can change the root.
        self.root = self._insert(self.root, price, sku)

    def _insert(self, node, price, sku):
        # If this position is empty, create a new node.
        if node is None:
            return AVLNode(price, sku)

        # Insert smaller prices on the left side.
        if price < node.price:
            node.left = self._insert(node.left, price, sku)

        # Insert larger prices on the right side.
        elif price > node.price:
            node.right = self._insert(node.right, price, sku)

        else:
            # If the price already exists, store the SKU in the same node.
            node.skus.add(sku)
            return node

        # Update height after insertion.
        node.height = 1 + max(self.get_height(node.left), self.get_height(node.right))

        # Check if the node became unbalanced.
        balance = self.get_balance(node)

        # Left Left case.
        if balance > 1 and price < node.left.price:
            return self.rotate_right(node)

        # Right Right case.
        if balance < -1 and price > node.right.price:
            return self.rotate_left(node)

        # Left Right case.
        if balance > 1 and price > node.left.price:
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)

        # Right Left case.
        if balance < -1 and price < node.right.price:
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)

        return node

    def remove(self, price, sku):
        # Public remove method.
        # It removes one SKU from the price index.
        self.root = self._remove(self.root, price, sku)

    def _remove(self, node, price, sku):
        # If the node is empty, there is nothing to remove.
        if node is None:
            return None

        # Search the left side if the price is smaller.
        if price < node.price:
            node.left = self._remove(node.left, price, sku)

        # Search the right side if the price is larger.
        elif price > node.price:
            node.right = self._remove(node.right, price, sku)

        else:
            # If this price has multiple SKUs, remove only this SKU.
            if sku in node.skus and len(node.skus) > 1:
                node.skus.remove(sku)
                return node

            # If the SKU is not stored here, leave the node unchanged.
            if sku not in node.skus:
                return node

            # If this node has only one child or no child, replace it directly.
            if node.left is None:
                return node.right

            if node.right is None:
                return node.left

            # If the node has two children, replace it with the smallest node
            # from the right subtree.
            successor = self._min_value_node(node.right)
            node.price = successor.price
            node.skus = successor.skus.copy()

            # Remove the successor node from the right subtree.
            node.right = self._remove_price_node(node.right, successor.price)

        # If the tree became empty after removal, return None.
        if node is None:
            return None

        # Update height after removal.
        node.height = 1 + max(self.get_height(node.left), self.get_height(node.right))

        # Rebalance the node if needed.
        return self._rebalance(node)

    def _remove_price_node(self, node, price):
        # This helper removes a full price node.
        # It is mainly used when replacing a deleted node with its successor.
        if node is None:
            return None

        if price < node.price:
            node.left = self._remove_price_node(node.left, price)

        elif price > node.price:
            node.right = self._remove_price_node(node.right, price)

        else:
            if node.left is None:
                return node.right

            if node.right is None:
                return node.left

            successor = self._min_value_node(node.right)
            node.price = successor.price
            node.skus = successor.skus.copy()
            node.right = self._remove_price_node(node.right, successor.price)

        node.height = 1 + max(self.get_height(node.left), self.get_height(node.right))
        return self._rebalance(node)

    def _min_value_node(self, node):
        # Find the smallest value in a subtree.
        current = node

        while current.left is not None:
            current = current.left

        return current

    def _rebalance(self, node):
        # This method checks balance and performs rotations if needed.
        balance = self.get_balance(node)

        # Left-heavy case.
        if balance > 1:
            if self.get_balance(node.left) < 0:
                node.left = self.rotate_left(node.left)

            return self.rotate_right(node)

        # Right-heavy case.
        if balance < -1:
            if self.get_balance(node.right) > 0:
                node.right = self.rotate_right(node.right)

            return self.rotate_left(node)

        return node

    def range_search(self, low, high):
        # Public method for finding all SKUs inside a price range.
        result = []
        self._range_search(self.root, low, high, result)
        return result

    def _range_search(self, node, low, high, result):
        # Stop when there are no more nodes to search.
        if node is None:
            return

        # If current price is greater than low, valid prices may exist on the left.
        if node.price > low:
            self._range_search(node.left, low, high, result)

        # If current price is inside the range, add its SKUs.
        if low <= node.price <= high:
            result.extend(node.skus)

        # If current price is less than high, valid prices may exist on the right.
        if node.price < high:
            self._range_search(node.right, low, high, result)