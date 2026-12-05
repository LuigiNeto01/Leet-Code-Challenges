from __future__ import annotations
from typing import List

class Solution:
    def maxSumDivThree(self, nums: List[int]) -> int:
        # dp[r] = maximum sum of a subset with remainder r modulo 3
        # Initialize: only remainder 0 is reachable (empty subset), sum = 0
        dp = [0, -10**9, -10**9]  # sentinel negative for unreachable states

        for x in nums:
            # Create a copy to avoid using updated values in the same iteration
            new_dp = dp[:]
            for r in range(3):
                # If current remainder state is reachable
                if dp[r] != -10**9:
                    new_rem = (r + x) % 3
                    candidate = dp[r] + x
                    if candidate > new_dp[new_rem]:
                        new_dp[new_rem] = candidate
            dp = new_dp

        # dp[0] holds the maximum sum divisible by 3 (or 0 if none)
        return dp[0]