class Solution:
    def shiftGrid(self, grid: list[list[int]], k: int) -> list[list[int]]:
        # Get dimensions
        m = len(grid)
        n = len(grid[0])
        total = m * n
        
        # Since shifting k times may cycle, reduce k to effective shifts
        # (k % total) because after total shifts grid returns to original
        k = k % total
        if k == 0:
            return grid  # No shift needed
        
        # Flatten grid into 1D list for easier manipulation
        flat = []
        for row in grid:
            flat.extend(row)
        
        # Perform shift: last k elements come to front
        # Using slicing to create shifted 1D array
        shifted = flat[-k:] + flat[:-k]
        
        # Build result 2D grid from shifted 1D array
        result = []
        idx = 0
        for i in range(m):
            row = []
            for j in range(n):
                row.append(shifted[idx])
                idx += 1
            result.append(row)
        
        return result