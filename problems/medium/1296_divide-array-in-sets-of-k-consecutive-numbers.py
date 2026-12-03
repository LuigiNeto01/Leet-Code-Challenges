from collections import Counter

class Solution:
    def isPossibleDivide(self, nums: list[int], k: int) -> bool:
        # If total elements not divisible by k, impossible to form groups of size k
        if len(nums) % k != 0:
            return False
        
        # Count frequency of each number
        freq = Counter(nums)
        
        # Sort unique numbers in ascending order
        # We process from smallest to largest to form consecutive groups
        for num in sorted(freq):
            # How many of this number are still available?
            count = freq[num]
            if count > 0:
                # Try to form 'count' groups starting with this number
                # Each group uses num, num+1, ..., num+k-1
                for next_num in range(num, num + k):
                    # If we need more of next_num than available, impossible
                    if freq[next_num] < count:
                        return False
                    # Reduce frequency for the used numbers
                    freq[next_num] -= count
        
        # All numbers successfully grouped
        return True