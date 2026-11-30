from math import gcd

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # Use binary search to find the nth ugly number.
        # Given a number x, we can count how many numbers <= x are divisible by a, b, or c
        # using the inclusion-exclusion principle.
        
        # Compute LCMs to help with inclusion-exclusion
        # LCM(x, y) = x * y // gcd(x, y)
        def lcm(x: int, y: int) -> int:
            return x * y // gcd(x, y)
        
        # Precompute pairwise and triple LCMs to avoid recomputation
        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)  # LCM of a, b, c
        
        # Inclusion-Exclusion: count numbers <= x divisible by a, b, or c
        def count_ugly(x: int) -> int:
            return (x // a + x // b + x // c
                    - x // ab - x // bc - x // ac
                    + x // abc)
        
        # Binary search for the smallest x such that count_ugly(x) >= n
        lo, hi = 1, 2 * 10**9  # result is guaranteed to be within [1, 2e9]
        while lo < hi:
            mid = (lo + hi) // 2
            if count_ugly(mid) >= n:
                hi = mid
            else:
                lo = mid + 1
        
        return lo