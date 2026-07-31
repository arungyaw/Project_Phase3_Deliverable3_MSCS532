# Dynamic Inventory Data Structures

## Project Overview

This project develops and optimizes data structures for a dynamic inventory management system using Python. The system manages products, categories, prices, stock quantities, and restocking priority.

The project includes the Phase 2 proof-of-concept implementation and the Phase 3 optimized implementation. Phase 3 adds optimization, stress testing, performance benchmarking, and graph output.

## Application Context

The application is a dynamic inventory management system for a retail, warehouse, or e-commerce setting. The system supports common inventory operations such as:

- Adding products
- Searching products by SKU
- Searching products by category
- Searching products by price range
- Updating product quantities
- Deleting products
- Finding products that need restocking

## Data Structures Used

The project uses these data structures:

- Hash table using a Python dictionary for fast SKU-based lookup
- Dictionary of sets for category indexing
- AVL tree for price-range searching
- Min-heap priority queue for restocking priority

## Phase 3 Optimizations

The Phase 3 optimized implementation includes:

- `slots=True` in the `Product` dataclass to reduce product object memory overhead
- Heap versioning to skip outdated restock entries after quantity updates
- Price-range caching to improve repeated price searches
- Product deletion support
- Better error handling for invalid inputs
- Stress testing and benchmarking with larger datasets

## Files

- `product.py`  
  Defines the `Product` class with memory optimization.

- `avl_tree.py`  
  Implements AVL insertion, deletion, balancing, and price-range search.

- `inventory_manager.py`  
  Contains the Phase 2 baseline inventory manager.

- `optimized_inventory_manager.py`  
  Contains the Phase 3 optimized inventory manager.

- `demo.py`  
  Demonstrates the main inventory operations.

- `test_inventory.py`  
  Runs basic correctness tests.

- `stress_test_phase3.py`  
  Runs Phase 3 edge-case and scaling tests.

- `benchmark_phase3.py`  
  Compares the Phase 2 baseline manager and Phase 3 optimized manager.

- `phase2_test_results.txt`  
  Stores basic test results.

- `phase3_stress_test_results.txt`  
  Stores Phase 3 stress test results.

- `phase3_performance_results.csv`  
  Stores benchmark results.

- `phase3_summary.txt`  
  Stores the benchmark summary.

- `phase3_runtime_graph.svg`  
  Shows the runtime comparison graph.

## How to Run the Project

Run the files from the project folder using PowerShell or terminal.

### 1. Run the demo

```bash
py demo.py
```

This demonstrates the main inventory operations using sample products.

### 2. Run the basic tests

```bash
py test_inventory.py
```

This checks basic operations such as SKU search, category search, price-range search, quantity update, restock priority, and deletion.

### 3. Run the Phase 3 stress tests

```bash
py stress_test_phase3.py
```

This tests edge cases such as duplicate SKUs, missing products, invalid price ranges, duplicate prices, negative quantities, product deletion, and a larger dataset of 5,000 products.

### 4. Run the Phase 3 benchmark

```bash
py benchmark_phase3.py
```

This compares the Phase 2 baseline manager with the Phase 3 optimized manager using datasets of 1,000, 5,000, and 10,000 products.

## Recommended Run Order

```bash
py demo.py
py test_inventory.py
py stress_test_phase3.py
py benchmark_phase3.py
```

## Output Files Created

After running the tests and benchmark, the project creates or updates these files:

```text
phase2_test_results.txt
phase3_stress_test_results.txt
phase3_performance_results.csv
phase3_summary.txt
phase3_runtime_graph.svg
```

## Phase 3 Results Summary

The Phase 3 benchmark showed that the optimized inventory manager performed better than the Phase 2 baseline manager.

For the largest dataset of 10,000 products:

- Baseline total time: 0.564595 seconds
- Optimized total time: 0.247079 seconds
- Overall improvement: 56.24%

The main improvement came from repeated price-range search caching. Heap versioning also made restock priority updates more reliable, and `slots=True` reduced product object overhead for larger datasets.

## Summary of Findings

The optimized implementation improved the performance and scalability of the inventory system. The hash table provided fast SKU lookup, the category index supported efficient category filtering, the AVL tree supported price-range searching, and the heap managed restocking priority.

The current system is still an in-memory Python implementation. Future improvements could include database storage, file-based inventory persistence, larger stress tests, and more advanced caching.
