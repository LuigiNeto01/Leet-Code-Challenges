from __future__ import annotations
from collections import Counter

class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        # Count frequencies of each value
        freq = Counter(arr)
        counts = list(freq.values())

        # If all frequencies are the same
        if len(set(counts)) == 1:
            # Only false when there are exactly two distinct values
            return len(freq) != 2

        # Otherwise, standard check: all frequencies are distinct
        return len(set(counts)) == len(counts)