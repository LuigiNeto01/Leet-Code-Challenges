from __future__ import annotations

class Solution:
    def longestSubsequence(self, arr: list[int], difference: int) -> int:
        # dp maps value -> length of longest arithmetic subsequence ending with that value
        dp = {}
        max_len = 0

        for x in arr:
            # The previous value in the arithmetic subsequence would be x - difference
            prev = x - difference
            # Extend the subsequence ending at prev (or start a new one of length 1)
            length = dp.get(prev, 0) + 1
            # Update dp for current value (keep maximum if seen before)
            dp[x] = max(dp.get(x, 0), length)
            # Track overall maximum length
            max_len = max(max_len, length)

        return max_len