"""Configuration settings for the Bloom filter experiment."""

from pathlib import Path

# Dataset configuration
KAGGLE_DATASET = "colinmorris/reddit-usernames"

# Experiment parameters
SAMPLE_SIZE = 1_000_000  # Maximum number of items to build the filter
TARGET_FALSE_POSITIVE_RATE = 0.01  # Target false-positive rate (1%)
QUERIES = 100_000  # Number of simulated queries
POSITIVE_RATE = 0.01  # Percentage of true hits in traffic (1%)

# Performance simulation
DATABASE_LATENCY_MS = 8.0  # Average database read latency (ms)
BLOOM_FILTER_COST_MS = 0.01  # Cost per Bloom filter check (ms)

# Output configuration
OUTPUT_DIR = Path("public/bloom")
CSV_OUTPUT_DIR = Path("data/reddit_usernames.csv")
FIGURE_DPI = 200
FIGURE_SIZE = (9.6, 5.4)  # 1920x1080 @ 200 dpi

# Random seed for reproducibility
RANDOM_SEED = 7
