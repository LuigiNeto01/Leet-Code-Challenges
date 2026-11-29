from __future__ import annotations
from collections import defaultdict
from typing import List

class Solution:
    def largestOverlap(self, img1: List[List[int]], img2: List[List[int]]) -> int:
        n = len(img1)
        
        # Step 1: Collect coordinates of all '1' cells in both images.
        ones1 = [(r, c) for r in range(n) for c in range(n) if img1[r][c] == 1]
        ones2 = [(r, c) for r in range(n) for c in range(n) if img2[r][c] == 1]
        
        # Step 2: If either image has no ones, overlap is zero.
        if not ones1 or not ones2:
            return 0
        
        # Step 3: Count how many times each translation vector appears.
        # Translation vector = cell in ones2 minus cell in ones1.
        # For each pair (pos1, pos2), compute the shift needed to align them.
        shift_counts = defaultdict(int)
        for r1, c1 in ones1:
            for r2, c2 in ones2:
                # shift = (dr, dc) that moves img1 to img2
                dr = r2 - r1
                dc = c2 - c1
                shift_counts[(dr, dc)] += 1
        
        # Step 4: The answer is the maximum count among all shifts.
        return max(shift_counts.values())