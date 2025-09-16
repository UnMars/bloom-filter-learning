"""Bloom Filter implementation for efficient membership testing."""

import math

import mmh3
from bitarray import bitarray


class BloomFilter:
    """A space-efficient probabilistic data structure for membership testing."""

    def __init__(self, n_items: int, target_p: float):
        """Initialize a Bloom filter."""
        m = math.ceil(-(n_items * math.log(target_p)) / (math.log(2) ** 2))

        # Calculate optimal number of hash functions
        k = max(1, round((m / n_items) * math.log(2)))

        self.m = m  # Bit array size
        self.k = k  # Number of hash functions
        self.bits = bitarray(m)
        self.bits.setall(0)  # Initialize all bits to 0

    def add(self, item: str) -> None:
        """Add an item to the Bloom filter."""
        for i in range(self.k):
            hash_value = mmh3.hash(item, i, signed=False) % self.m
            self.bits[hash_value] = 1

    def contains(self, item: str) -> bool:
        """Check if an item might be in the Bloom filter."""
        for i in range(self.k):
            hash_value = mmh3.hash(item, i, signed=False) % self.m
            if not self.bits[hash_value]:
                return False
        return True

    @property
    def memory_mb(self) -> float:
        """Return memory usage in megabytes."""
        return (self.m / 8) / (1024 * 1024)

    @property
    def bit_count(self) -> int:
        """Return number of bits set to 1."""
        return self.bits.count(1)

    @property
    def load_factor(self) -> float:
        """Return the ratio of set bits to total bits."""
        return self.bit_count / self.m
