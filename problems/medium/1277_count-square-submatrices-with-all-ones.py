from __future__ import annotations

class Solution:
    def countSquares(self, matrix: list[list[int]]) -> int:
        # Get dimensions of the matrix
        rows = len(matrix)
        cols = len(matrix[0])
        
        # dp[i][j] = size of largest square with bottom-right corner at (i,j)
        # We'll modify the matrix in-place to save space (or use a separate dp)
        # Using a separate dp for clarity
        dp = [[0] * cols for _ in range(rows)]
        total_squares = 0
        
        # Iterate through each cell in the matrix
        for i in range(rows):
            for j in range(cols):
                # If current cell is 1, it can potentially form a square
                if matrix[i][j] == 1:
                    # For first row or first column, square can only be size 1
                    if i == 0 or j == 0:
                        dp[i][j] = 1
                    else:
                        # The size of the square ending at (i,j) is determined by
                        # the minimum of the squares ending at (i-1,j), (i,j-1), (i-1,j-1) plus 1
                        # This works because if any of those adjacent squares is smaller,
                        # the current cell cannot extend a larger square
                        dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1
                    
                    # Add the size of the largest square ending here to total
                    # This counts all squares of sizes 1,2,...,dp[i][j] that end here
                    total_squares += dp[i][j]
        
        return total_squares