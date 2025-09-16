"""Visualization module for Bloom filter experiment results."""

from typing import Any

import matplotlib.pyplot as plt

from .config import FIGURE_DPI, FIGURE_SIZE, OUTPUT_DIR


def create_performance_plots(results: dict[str, Any]) -> None:
    """Create performance comparison plots.

    Args:
        results: Dictionary containing experiment results

    """
    # Create output directory
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Extract data
    sample_size = results["sample_size"]
    queries = results["total_queries"]
    target_fpr = results["target_fpr"]
    actual_fpr = results["actual_fpr"]

    baseline_reads = results["baseline_reads"]
    bloom_reads = results["bloom_reads"]
    avoided_reads = results["avoided_reads"]

    baseline_latency = results["baseline_latency_ms"] / queries
    bloom_latency = results["bloom_latency_ms"] / queries

    # Create figure
    fig, axes = plt.subplots(1, 2, figsize=FIGURE_SIZE)
    fig.suptitle(
        f"Bloom Filter Performance — n={sample_size:,}, q={queries:,}, "
        f"p={target_fpr * 100:.1f}%, FPR≈{actual_fpr * 100:.2f}%",
        fontsize=11,
    )

    # Left plot: Database reads comparison
    ax = axes[0]
    labels = ["Baseline", "Bloom-first"]
    values = [baseline_reads, bloom_reads]
    colors = ["#2563eb", "#16a34a"]

    bars = ax.bar(labels, values, color=colors)
    ax.set_ylabel("Database reads")
    ax.set_title(
        f"Saved: {avoided_reads:,} ({100 * avoided_reads / baseline_reads:.1f}%)"
    )

    # Add value labels on bars
    for bar, value in zip(bars, values, strict=False):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"{value:,}",
            ha="center",
            va="bottom",
            fontsize=9,
        )

    ax.grid(True, axis="y", alpha=0.25)

    # Right plot: Latency comparison
    ax = axes[1]
    labels = ["Baseline", "Bloom-first"]
    values = [baseline_latency, bloom_latency]
    colors = ["#f59e0b", "#7c3aed"]

    bars = ax.bar(labels, values, color=colors)
    ax.set_ylabel("Latency per query (ms)")
    ax.set_title("Latency impact")

    # Add value labels on bars
    for bar, value in zip(bars, values, strict=False):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"{value:.3f} ms",
            ha="center",
            va="bottom",
            fontsize=9,
        )

    ax.grid(True, axis="y", alpha=0.25)

    # Adjust layout and save
    fig.tight_layout(rect=[0, 0, 1, 0.93])

    output_path = OUTPUT_DIR / "bloom_performance.png"
    fig.savefig(output_path, dpi=FIGURE_DPI)
    plt.close(fig)

    print(f"[OK] Chart saved: {output_path}")


def print_results_summary(results: dict[str, Any]) -> None:
    """Print a summary of the experiment results.

    Args:
        results: Dictionary containing experiment results

    """
    bloom_filter = results["bloom_filter"]

    print("\n" + "=" * 60)
    print("BLOOM FILTER EXPERIMENT RESULTS")
    print("=" * 60)

    print("\nConfiguration:")
    print(f"  • Items in filter: {results['sample_size']:,}")
    print(f"  • Simulated queries: {results['total_queries']:,}")
    print(f"  • Positive rate: {results['positive_rate'] * 100:.1f}%")
    print(f"  • Target false positive rate: {results['target_fpr'] * 100:.2f}%")
    print(f"  • Actual false positive rate: {results['actual_fpr'] * 100:.2f}%")

    print("\nBloom Filter:")
    print(f"  • Bit array size: {bloom_filter.m:,} bits")
    print(f"  • Number of hash functions: {bloom_filter.k}")
    print(f"  • Memory used: {bloom_filter.memory_mb:.2f} MB")
    print(f"  • Load factor: {bloom_filter.load_factor:.3f}")

    print("\nPerformance:")
    print(f"  • DB reads (baseline): {results['baseline_reads']:,}")
    print(f"  • DB reads (bloom): {results['bloom_reads']:,}")
    print(
        f"  • Avoided reads: {results['avoided_reads']:,} ({100 * results['avoided_reads'] / results['baseline_reads']:.1f}%)"
    )
    print(f"  • False positives: {results['false_positives']:,}")

    print("\nAverage latency per query:")
    print(
        f"  • Baseline: {results['baseline_latency_ms'] / results['total_queries']:.3f} ms"
    )
    print(
        f"  • Bloom-first: {results['bloom_latency_ms'] / results['total_queries']:.3f} ms"
    )

    print("=" * 60)
