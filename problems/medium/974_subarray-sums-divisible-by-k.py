class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        # Approach: Use prefix sum with modulo and count remainders.
        # Key insight: If two prefix sums have the same remainder modulo k,
        # the subarray between them has a sum divisible by k.
        # We handle negative remainders by normalizing them to [0, k-1].
        
        # remainder_count[r] = number of prefix sums seen so far with remainder r
        remainder_count = [0] * k
        remainder_count[0] = 1  # empty prefix sum contributes remainder 0
        
        prefix_sum = 0
        result = 0
        
        for num in nums:
            # Update prefix sum
            prefix_sum += num
            
            # Compute normalized remainder: handle negative values correctly
            # In Python, % yields non-negative result already, but we keep the logic clear
            remainder = prefix_sum % k
            
            # Every prefix sum with the same remainder before the current index
            # forms a valid subarray with the current prefix (exclusive of old, inclusive of current)
            result += remainder_count[remainder]
            
            # Increment count for this remainder for future iterations
            remainder_count[remainder] += 1
        
        return result