# Dynamic Inventory Data Structures

## Purpose

This project implements and optimizes data structures for a dynamic inventory management system using Python. The system supports product lookup, category filtering, price-range searching, quantity updates, product deletion, and restocking priority.

## Project Phase

This repository now includes Phase 3 work. Phase 3 expands the Phase 2 proof of concept by adding optimization, scalability testing, stress testing, performance benchmarking, and graph output.

## Data Structures Used

- Hash table using a Python dictionary for SKU-based lookup.
- Dictionary of sets for category indexing.
- AVL tree for price-range searching.
- Min-heap priority queue for restocking priority.

## Phase 3 Optimizations

- Used `slots=True` in the Product dataclass to reduce object memory overhead.
- Added heap versioning in `optimized_inventory_manager.py` to skip outdated restock entries more reliably.
- Added price-range caching for repeated price searches.
- Added product deletion and improved error handling.
- Added benchmark and stress test files for larger datasets.

## Files

- `product.py`: Defines the Product class with memory optimization.
- `avl_tree.py`: Implements AVL insertion, deletion, and range search.
- `inventory_manager.py`: Phase 2 baseline inventory manager.
- `optimized_inventory_manager.py`: Phase 3 optimized inventory manager.
- `demo.py`: Demonstrates main operations using the optimized manager.
- `test_inventory.py`: Runs basic correctness tests.
- `stress_test_phase3.py`: Runs advanced edge-case and scaling tests.
- `benchmark_phase3.py`: Runs performance benchmarks and creates CSV, summary, and SVG graph files.
- `phase2_test_results.txt`: Stores basic test results.
- `phase3_stress_test_results.txt`: Created after running Phase 3 stress tests.
- `phase3_performance_results.csv`: Created after running Phase 3 benchmarks.
- `phase3_summary.txt`: Created after running Phase 3 benchmarks.
- `phase3_runtime_graph.svg`: Created after running Phase 3 benchmarks.

## How to Run

Run the demo:

```bash
py demo.py
py test_inventory.py
py stress_test_phase3.py
py benchmark_phase3.py
