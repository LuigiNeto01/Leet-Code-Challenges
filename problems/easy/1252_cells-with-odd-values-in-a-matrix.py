from __future__ import annotations

class Solution:
    def oddCells(self, m: int, n: int, indices: list[list[int]]) -> int:
        # Use arrays to track how many times each row and column is incremented
        row_count = [0] * m
        col_count = [0] * n
        
        # Count how many times each row and column gets incremented
        for r, c in indices:
            row_count[r] += 1
            col_count[c] += 1
        
        # Count odd-valued cells by analyzing row and column parity
        # A cell is odd if (row_increments + col_increments) is odd
        # This happens when exactly one of them is odd (parity differs)
        odd_rows = sum(1 for cnt in row_count if cnt % 2 == 1)
        even_rows = m - odd_rows
        odd_cols = sum(1 for cnt in col_count if cnt % 2 == 1)
        even_cols = n - odd_cols
        
        # Odd cells = (odd rows * even columns) + (even rows * odd columns)
        # Because odd row + even col = odd, and even row + odd col = odd
        return odd_rows * even_cols + even_rows * odd_cols