import csv
import random
import time
import tracemalloc

from product import Product
from inventory_manager import InventoryManager
from optimized_inventory_manager import OptimizedInventoryManager


def create_products(size):
    # Create a repeatable set of products for benchmarking.
    # I use the same random seed so both managers get the same style of data.
    random.seed(42)

    categories = ["Electronics", "Office", "Home", "Clothing", "Sports"]
    products = []

    for number in range(1, size + 1):
        sku = f"SKU{number:06d}"
        name = f"Product {number}"
        category = categories[number % len(categories)]
        price = round(random.uniform(1, 500), 2)
        quantity = random.randint(0, 100)
        reorder_level = random.randint(5, 25)

        products.append(Product(sku, name, category, price, quantity, reorder_level))

    return products


def benchmark_manager(manager_class, size):
    # This function runs the same workload on one manager class.
    # It returns the timing and memory results.

    products = create_products(size)
    manager = manager_class()

    # Track memory used during this benchmark.
    tracemalloc.start()

    # Measure product insertion time.
    start = time.perf_counter()

    for product in products:
        manager.add_product(product)

    build_seconds = time.perf_counter() - start

    # Prepare repeated operations.
    sample_skus = [products[i].sku for i in range(0, size, max(1, size // 100))]
    sample_categories = ["Electronics", "Office", "Home"]
    price_ranges = [(10, 50), (50, 100), (100, 250), (250, 500)]

    # Measure SKU lookup time.
    start = time.perf_counter()

    for sku in sample_skus:
        manager.search_by_sku(sku)

    sku_lookup_seconds = time.perf_counter() - start

    # Measure category search time.
    start = time.perf_counter()

    for category in sample_categories:
        manager.search_by_category(category)

    category_search_seconds = time.perf_counter() - start

    # Measure first price-range search time.
    # For the optimized manager, this fills the cache.
    start = time.perf_counter()

    for low, high in price_ranges:
        manager.search_by_price_range(low, high)

    price_range_first_seconds = time.perf_counter() - start

    # Measure repeated price-range search time.
    # The optimized manager should benefit from cached results here.
    start = time.perf_counter()

    for _ in range(25):
        for low, high in price_ranges:
            manager.search_by_price_range(low, high)

    price_range_repeated_seconds = time.perf_counter() - start

    # Measure quantity update time.
    start = time.perf_counter()

    for sku in sample_skus:
        manager.update_quantity(sku, 1)

    update_seconds = time.perf_counter() - start

    # Measure restock retrieval time.
    # This operation removes valid heap entries, so it is tested after updates.
    start = time.perf_counter()

    for _ in range(20):
        manager.get_next_restock_item()

    restock_seconds = time.perf_counter() - start

    # Capture memory use.
    current_memory, peak_memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    total_seconds = (
        build_seconds
        + sku_lookup_seconds
        + category_search_seconds
        + price_range_first_seconds
        + price_range_repeated_seconds
        + update_seconds
        + restock_seconds
    )

    return {
        "dataset_size": size,
        "manager_type": manager_class.__name__,
        "build_seconds": build_seconds,
        "sku_lookup_seconds": sku_lookup_seconds,
        "category_search_seconds": category_search_seconds,
        "price_range_first_seconds": price_range_first_seconds,
        "price_range_repeated_seconds": price_range_repeated_seconds,
        "update_seconds": update_seconds,
        "restock_seconds": restock_seconds,
        "total_seconds": total_seconds,
        "peak_memory_kb": peak_memory / 1024,
    }


def write_csv(results):
    # Save benchmark results so they can be used in the Phase 3 report.
    fieldnames = [
        "dataset_size",
        "manager_type",
        "build_seconds",
        "sku_lookup_seconds",
        "category_search_seconds",
        "price_range_first_seconds",
        "price_range_repeated_seconds",
        "update_seconds",
        "restock_seconds",
        "total_seconds",
        "peak_memory_kb",
    ]

    with open("phase3_performance_results.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for row in results:
            writer.writerow(row)


def write_summary(results):
    # Write a short readable summary for the report.
    largest_size = max(row["dataset_size"] for row in results)

    baseline = None
    optimized = None

    for row in results:
        if row["dataset_size"] == largest_size and row["manager_type"] == "InventoryManager":
            baseline = row

        if row["dataset_size"] == largest_size and row["manager_type"] == "OptimizedInventoryManager":
            optimized = row

    with open("phase3_summary.txt", "w") as file:
        file.write("Phase 3 Benchmark Summary\n")
        file.write("=========================\n\n")

        file.write(f"Largest dataset tested: {largest_size} products\n\n")

        if baseline and optimized:
            improvement = (
                (baseline["total_seconds"] - optimized["total_seconds"])
                / baseline["total_seconds"]
                * 100
            )

            file.write(f"Baseline total time: {baseline['total_seconds']:.6f} seconds\n")
            file.write(f"Optimized total time: {optimized['total_seconds']:.6f} seconds\n")
            file.write(f"Overall improvement: {improvement:.2f}%\n\n")

            file.write("Main optimization impact:\n")
            file.write("- Repeated price-range searches improved because cached results were reused.\n")
            file.write("- Heap versioning made outdated restock entries easier to detect.\n")
            file.write("- slots=True reduced product object overhead for larger datasets.\n")
        else:
            file.write("Could not calculate improvement because one result was missing.\n")


def write_svg_graph(results):
    # Create a simple SVG bar graph without needing matplotlib.
    # This keeps the project easy to run with only Python standard libraries.

    graph_rows = []

    for row in results:
        graph_rows.append(
            {
                "label": f"{row['manager_type']} {row['dataset_size']}",
                "seconds": row["total_seconds"],
            }
        )

    max_seconds = max(row["seconds"] for row in graph_rows)

    width = 1000
    bar_height = 28
    gap = 18
    left_margin = 260
    top_margin = 40
    chart_width = 650
    height = top_margin + len(graph_rows) * (bar_height + gap) + 60

    svg_lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">',
        '<text x="20" y="25" font-size="20">Phase 3 Total Runtime Comparison</text>',
    ]

    y = top_margin

    for row in graph_rows:
        label = row["label"]
        seconds = row["seconds"]

        bar_width = 0

        if max_seconds > 0:
            bar_width = int((seconds / max_seconds) * chart_width)

        svg_lines.append(f'<text x="20" y="{y + 20}" font-size="13">{label}</text>')
        svg_lines.append(
            f'<rect x="{left_margin}" y="{y}" width="{bar_width}" height="{bar_height}" />'
        )
        svg_lines.append(
            f'<text x="{left_margin + bar_width + 8}" y="{y + 20}" font-size="13">{seconds:.6f}s</text>'
        )

        y += bar_height + gap

    svg_lines.append("</svg>")

    with open("phase3_runtime_graph.svg", "w") as file:
        file.write("\n".join(svg_lines))


def main():
    # Dataset sizes used to test scalability.
    sizes = [1000, 5000, 10000]
    results = []

    # Run benchmark for both Phase 2 baseline and Phase 3 optimized manager.
    for size in sizes:
        print(f"Running baseline benchmark for {size} products...")
        baseline_result = benchmark_manager(InventoryManager, size)
        results.append(baseline_result)

        print(f"Running optimized benchmark for {size} products...")
        optimized_result = benchmark_manager(OptimizedInventoryManager, size)
        results.append(optimized_result)

    # Save all outputs needed for the report.
    write_csv(results)
    write_summary(results)
    write_svg_graph(results)

    print("\nBenchmark complete.")
    print("Created phase3_performance_results.csv")
    print("Created phase3_summary.txt")
    print("Created phase3_runtime_graph.svg")


if __name__ == "__main__":
    main()