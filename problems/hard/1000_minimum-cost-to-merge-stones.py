from __future__ import annotations
from itertools import accumulate

class Solution:
    def mergeStones(self, stones: list[int], k: int) -> int:
        n = len(stones)
        # For it to be possible to merge into one pile, we need:
        # (n-1) must be divisible by (k-1)
        # Because each merge reduces the number of piles by (k-1)
        if (n - 1) % (k - 1) != 0:
            return -1
        
        # Prefix sum for O(1) range sum queries
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + stones[i]
        
        # dp[i][j] = minimum cost to merge stones[i:j+1] into as few piles as possible
        # but we always try to merge into exactly one pile when possible
        INF = float('inf')
        dp = [[0] * n for _ in range(n)]
        
        # Length of subarray: we need to consider lengths starting from k (minimum mergable)
        for length in range(k, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                dp[i][j] = INF
                # Try splitting the subarray into two parts where the left part can be merged
                # into exactly one pile (i.e., its length fulfills the condition).
                # The split point 'mid' must jump by k-1 to ensure the left part can be merged
                # into exactly one pile.
                for mid in range(i, j, k - 1):
                    # dp[i][mid] is cost to merge left part into one pile
                    # dp[mid+1][j] is cost for the rest (may not be one pile yet)
                    dp[i][j] = min(dp[i][j], dp[i][mid] + dp[mid + 1][j])
                
                # If the total length (in terms of piles after reduction) can be merged into one,
                # we add the cost of the final merge (sum of all stones in the segment).
                # This is possible when (length - 1) % (k - 1) == 0.
                if (length - 1) % (k - 1) == 0:
                    dp[i][j] += prefix[j + 1] - prefix[i]
        
        return dp[0][n - 1]