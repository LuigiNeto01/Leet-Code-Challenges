class Solution:
    def minimumSwap(self, s1: str, s2: str) -> int:
        """
        We only care about positions where s1[i] != s2[i].
        There are two types of mismatches:
          'x' in s1, 'y' in s2 -> call it 'xy'
          'y' in s1, 'x' in s2 -> call it 'yx'
        
        Each swap can fix at most two mismatches:
        - Swapping within same type (e.g., two 'xy' mismatches) = 1 swap fixes both.
        - Swapping across types (one 'xy' and one 'yx') = 2 swaps fix both.
        """
        
        # Count mismatches of each type
        xy = 0  # s1 has 'x', s2 has 'y'
        yx = 0  # s1 has 'y', s2 has 'x'
        
        for a, b in zip(s1, s2):
            if a == b:
                continue
            if a == 'x' and b == 'y':
                xy += 1
            else:  # a == 'y' and b == 'x'
                yx += 1
        
        # Total mismatches must be even for it to be possible
        # because each swap changes two positions, so parity must match
        if (xy + yx) % 2 == 1:
            return -1
        
        # Each pair of same-type mismatches takes 1 swap
        swaps = xy // 2 + yx // 2
        
        # If we have one cross-type pair left (one 'xy' and one 'yx'),
        # it takes 2 swaps to fix
        if xy % 2 == 1:  # then yx % 2 is also 1 since total is even
            swaps += 2
        
        return swaps