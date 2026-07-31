from dataclasses import dataclass


@dataclass(slots=True)
class Product:
    # This class stores the basic information for each product.
    # I am using slots=True to reduce memory use when many Product objects are created.
    # This is useful for Phase 3 because we are testing the system with larger datasets.

    sku: str            # Unique product ID used for fast lookup
    name: str           # Product name
    category: str       # Product category, such as Electronics or Office
    price: float        # Product price
    quantity: int       # Current stock quantity
    reorder_level: int  # Minimum quantity before the item should be restocked