from collections import deque

class Solution:
    def shortestSubarray(self, nums: list[int], k: int) -> int:
        # Use prefix sums to quickly compute subarray sums.
        # We need: for some i < j, prefix[j] - prefix[i] >= k.
        # To minimize length, we want the largest valid difference while keeping j - i small.
        # A deque stores candidate indices i with increasing prefix sums.
        # This works because if we have a later index with a smaller prefix sum,
        # it will produce larger differences and shorter lengths for future right endpoints.
        
        n = len(nums)
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]
        
        dq = deque()  # stores indices of prefix sums, in increasing order of prefix value
        min_len = float('inf')
        
        for i in range(n + 1):
            # While there are candidates and the current prefix - the front's prefix >= k
            # -> we found a valid subarray ending at i-1 (since prefix[i] - prefix[dq[0]] >= k)
            while dq and prefix[i] - prefix[dq[0]] >= k:
                min_len = min(min_len, i - dq[0])
                dq.popleft()  # remove front because any longer subarray starting here is worse
            
            # Maintain increasing prefix sums in deque:
            # If prefix[i] <= prefix[dq[-1]], then dq[-1] can never be a better start for future ends
            # because i is later and has smaller prefix → gives larger difference for same j
            while dq and prefix[i] <= prefix[dq[-1]]:
                dq.pop()
            
            dq.append(i)
        
        return min_len if min_len != float('inf') else -1