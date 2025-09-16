"""Simulation module for testing Bloom filter performance."""

import random
from pathlib import Path

import kagglehub
import pandas as pd

from .bloom_filter import BloomFilter
from .config import (
    BLOOM_FILTER_COST_MS,
    DATABASE_LATENCY_MS,
    KAGGLE_DATASET,
    POSITIVE_RATE,
    QUERIES,
    RANDOM_SEED,
    SAMPLE_SIZE,
    TARGET_FALSE_POSITIVE_RATE,
)


def load_users() -> list[str]:
    """Load usernames from Kaggle dataset."""
    print("Downloading dataset from Kaggle...")

    # Download dataset and get the path
    dataset_path = kagglehub.dataset_download(KAGGLE_DATASET)
    print(f"Dataset downloaded to: {dataset_path}")

    # Look for CSV files in the dataset directory

    csv_files = [
        f.name for f in Path(dataset_path).iterdir() if f.suffix == ".csv"
    ]
    if not csv_files:
        raise FileNotFoundError("No CSV file found in the downloaded dataset")

    # Use the first CSV file found
    csv_file_path = Path(dataset_path) / csv_files[0]
    print(f"Loading data from: {csv_file_path}")

    # Load the CSV file
    df = pd.read_csv(csv_file_path)
    print(f"Dataset shape: {df.shape}")
    print("First 5 records:")
    print(df.head())

    # Extract usernames from the 'author' column
    users = df["author"].dropna().astype(str).str.strip()
    return users[users != ""].tolist()


def create_test_dataset(users: list[str]) -> tuple[list[str], set]:
    """Create a test dataset by sampling users."""
    rng = random.Random(RANDOM_SEED)
    sample = rng.sample(users, min(SAMPLE_SIZE, len(users)))
    existing = set(sample)
    return sample, existing


def generate_queries(existing_users: set) -> tuple[list[str], list[bool]]:
    """Generate test queries with known ground truth."""
    rng = random.Random(RANDOM_SEED)

    n_positives = int(QUERIES * POSITIVE_RATE)
    positive_queries = rng.sample(
        list(existing_users), min(n_positives, len(existing_users))
    )

    negative_queries = []
    while len(negative_queries) < (QUERIES - len(positive_queries)):
        candidate = f"u_{rng.randrange(10**12)}"
        if candidate not in existing_users:
            negative_queries.append(candidate)

    all_queries = positive_queries + negative_queries
    truth_values = [True] * len(positive_queries) + [False] * len(
        negative_queries
    )

    return all_queries, truth_values


def simulate_baseline_performance() -> tuple[int, float]:
    """Simulate baseline performance (database read for every query)."""
    total_reads = QUERIES
    total_latency_ms = total_reads * DATABASE_LATENCY_MS
    return total_reads, total_latency_ms


def simulate_bloom_filter_performance(
    bloom_filter: BloomFilter, queries: list[str], truth_values: list[bool]
) -> tuple[int, int, int, float, float]:
    """Simulate Bloom filter performance."""
    db_reads = 0
    avoided_reads = 0
    false_positives = 0

    for query, is_positive in zip(queries, truth_values, strict=False):
        if bloom_filter.contains(query):
            db_reads += 1
            if not is_positive:
                false_positives += 1
        else:
            avoided_reads += 1

    total_latency_ms = (
        db_reads * DATABASE_LATENCY_MS + QUERIES * BLOOM_FILTER_COST_MS
    )

    negative_count = truth_values.count(False)
    false_positive_rate = (
        (false_positives / negative_count) if negative_count else 0.0
    )

    return (
        db_reads,
        avoided_reads,
        false_positives,
        total_latency_ms,
        false_positive_rate,
    )


def run_experiment() -> dict:
    """Run the complete Bloom filter experiment."""
    print("Loading usernames from dataset...")
    users = load_users()
    print(f"Loaded {len(users):,} usernames")

    sample_users, existing_users = create_test_dataset(users)
    print(f"Created test dataset with {len(sample_users):,} users")

    print("Building Bloom filter...")
    bloom_filter = BloomFilter(len(sample_users), TARGET_FALSE_POSITIVE_RATE)
    for user in sample_users:
        bloom_filter.add(user)

    print(
        f"Bloom filter: {bloom_filter.m:,} bits, {bloom_filter.k} hash functions, "
        f"{bloom_filter.memory_mb:.2f} MB"
    )

    print("Generating test queries...")
    queries, truth_values = generate_queries(existing_users)

    print("Running simulations...")
    baseline_reads, baseline_latency = simulate_baseline_performance()
    bloom_reads, avoided_reads, false_positives, bloom_latency, fpr = (
        simulate_bloom_filter_performance(bloom_filter, queries, truth_values)
    )

    return {
        "sample_size": len(sample_users),
        "total_queries": QUERIES,
        "positive_rate": POSITIVE_RATE,
        "target_fpr": TARGET_FALSE_POSITIVE_RATE,
        "actual_fpr": fpr,
        "bloom_filter": bloom_filter,
        "baseline_reads": baseline_reads,
        "bloom_reads": bloom_reads,
        "avoided_reads": avoided_reads,
        "false_positives": false_positives,
        "baseline_latency_ms": baseline_latency,
        "bloom_latency_ms": bloom_latency,
        "queries": queries,
        "truth_values": truth_values,
    }
