from typing import List

class Solution:
    def twoCitySchedCost(self, costs: List[List[int]]) -> int:
        # Sort by the cost difference (costA - costB).
        # A negative diff means it's cheaper to send this person to city A,
        # a positive diff means cheaper to city B. Sorting by this diff
        # groups the "best for A" people first.
        costs.sort(key=lambda x: x[0] - x[1])

        n = len(costs) // 2  # exactly half will go to each city
        total = 0

        # First n people (most advantageous for A) go to city A
        for i in range(n):
            total += costs[i][0]

        # Remaining n people go to city B
        for i in range(n, 2 * n):
            total += costs[i][1]

        return total