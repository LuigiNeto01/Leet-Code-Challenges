from __future__ import annotations
from typing import List

class Solution:
    def findSolution(self, customfunction: 'CustomFunction', z: int) -> List[List[int]]:
        """
        Finds all positive integer pairs (x, y) such that f(x, y) == z.
        The function is monotonically increasing in both x and y.
        We use a two-pointer approach: start x at 1, y at the maximum possible value (1000).
        Because of monotonicity, if f(x,y) is too large, we decrease y; if too small, we increase x.
        """
        result = []
        # Constraints say x,y <= 1000, and positive integers start at 1.
        x = 1
        y = 1000
        while x <= 1000 and y >= 1:
            current = customfunction.f(x, y)
            if current == z:
                result.append([x, y])
                # Found a valid pair. Since f increases with both variables,
                # we can move x forward (increase f) and y backward (decrease f)
                # to continue searching without missing pairs.
                x += 1
                y -= 1
            elif current < z:
                # f(x, y) is too small, increase x to make f larger.
                x += 1
            else:
                # f(x, y) is too large, decrease y to make f smaller.
                y -= 1
        return result