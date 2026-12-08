from __future__ import annotations  # ensure forward compatibility for type hints

class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        # Count numbers whose string length is even
        count = 0
        for num in nums:
            if len(str(num)) % 2 == 0:  # even number of digits
                count += 1
        return count