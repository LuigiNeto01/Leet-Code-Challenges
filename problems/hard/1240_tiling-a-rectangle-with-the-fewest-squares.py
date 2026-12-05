from functools import lru_cache
from typing import List, Tuple

class Solution:
    def tilingRectangle(self, n: int, m: int) -> int:
        # Make sure n is the larger dimension (rows) and m is the smaller (columns)
        # This reduces state space because we store a tuple of length m.
        if n < m:
            n, m = m, n

        # State: a tuple `heights` of length m, where heights[j] is the number
        # of filled cells in column j (starting from the top). Initially all 0.
        # The goal is to reach a state where all heights == n.

        @lru_cache(maxsize=None)
        def min_squares(heights: Tuple[int, ...]) -> int:
            # If all columns are filled, no more squares needed.
            if all(h == n for h in heights):
                return 0

            # Find the lowest row among all columns (minimum height)
            min_h = min(heights)
            # Leftmost column that has this minimum height
            start = heights.index(min_h)

            # Determine the maximum possible square size.
            # It extends to the right as long as columns have the same height
            # and does not exceed the bottom of the rectangle.
            max_size = 0
            for s in range(1, min(n - min_h, m - start) + 1):
                # All columns in [start, start+s-1] must have height == min_h
                if all(heights[j] == min_h for j in range(start, start + s)):
                    max_size = s
                else:
                    break

            # Try squares from largest to smallest (prunes faster)
            best = n * m  # upper bound: each cell as a 1x1 square
            for size in range(max_size, 0, -1):
                new_heights = list(heights)
                for j in range(start, start + size):
                    new_heights[j] = min_h + size
                best = min(best, 1 + min_squares(tuple(new_heights)))
            return best

        # Initial state: all columns empty (height 0)
        return min_squares(tuple([0] * m))