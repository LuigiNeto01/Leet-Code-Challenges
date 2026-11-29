from __future__ import annotations
from typing import List

class Solution:
    def canMakePaliQueries(self, s: str, queries: List[List[int]]) -> List[bool]:
        # Precompute prefix XOR for each character's parity (bitmask of 26 bits)
        # prefix[i] = bitmask of frequencies parity from s[0] to s[i-1] inclusive
        n = len(s)
        prefix = [0] * (n + 1)
        for i, ch in enumerate(s):
            # Flip the bit corresponding to current character (0..25)
            prefix[i + 1] = prefix[i] ^ (1 << (ord(ch) - ord('a')))
        
        # For each query determine if substring can be rearranged to palindrome
        # with at most k replacements
        res = []
        for left, right, k in queries:
            # Bitmask for substring s[left:right+1]
            mask = prefix[right + 1] ^ prefix[left]
            # Count bits set = number of characters with odd frequency
            odd_count = mask.bit_count()
            # To form palindrome, we need at most 1 odd count.
            # Each replacement can fix one odd count by
            # turning a pair of odd-count letters into even; each replacement fixes 2 odds.
            # So required replacements = odd_count // 2, because we can replace any char
            # to match another odd-count char (reducing odd count by 2 per replacement).
            res.append(odd_count // 2 <= k)
        
        return res