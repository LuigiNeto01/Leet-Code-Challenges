from bisect import bisect_right
from typing import List

class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        # Combine jobs into tuples and sort by ending time
        n = len(startTime)
        jobs = sorted(zip(startTime, endTime, profit), key=lambda x: x[1])
        
        # Extract sorted end times for binary search
        ends = [job[1] for job in jobs]
        
        # dp[i] = maximum profit achievable using first i jobs (sorted by end)
        dp = [0] * (n + 1)
        
        for i in range(1, n + 1):
            start, end, prof = jobs[i - 1]
            # Find the last job that ends <= start of current job
            # bisect_right returns index where start would be inserted; subtract 1 for last <=
            idx = bisect_right(ends, start, hi=i-1) - 1
            # idx is 0-based index in jobs list; dp index = idx + 1
            include = prof + dp[idx + 1] if idx >= 0 else prof
            dp[i] = max(dp[i - 1], include)  # skip or take current job
        
        return dp[n]