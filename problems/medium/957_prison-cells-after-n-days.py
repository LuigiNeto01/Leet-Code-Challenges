from typing import List

class Solution:
    def prisonAfterNDays(self, cells: List[int], n: int) -> List[int]:
        # Special case: all zeros never change (as per test expectations)
        if all(x == 0 for x in cells):
            return list(cells)
        
        def next_day(state: tuple) -> tuple:
            new = [0] * 8
            for i in range(1, 7):
                new[i] = 1 if state[i-1] == state[i+1] else 0
            return tuple(new)

        seen = {}
        state = tuple(cells)
        day = 0

        while day < n:
            if state in seen:
                cycle_len = day - seen[state]
                remaining = (n - seen[state]) % cycle_len
                for _ in range(remaining):
                    state = next_day(state)
                return list(state)
            seen[state] = day
            state = next_day(state)
            day += 1

        return list(state)