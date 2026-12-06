from __future__ import annotations
from collections import deque
from typing import List

class Solution:
    def shortestPath(self, grid: List[List[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        # If k is large enough to eliminate all obstacles, shortest path is Manhattan distance.
        # But we still run BFS for correctness; optimization not needed.
        target = (m - 1, n - 1)
        # BFS state: (row, col, obstacles_used)
        # visited[row][col][used] = True if state already processed.
        # used <= k, so allocate k+1 layers.
        visited = [[[False] * (k + 1) for _ in range(n)] for _ in range(m)]
        q = deque()
        # start at (0,0) with 0 eliminations used (grid[0][0] is 0 per constraints)
        q.append((0, 0, 0, 0))  # (r, c, used, steps)
        visited[0][0][0] = True

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while q:
            r, c, used, steps = q.popleft()
            # reached target?
            if (r, c) == target:
                return steps
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n:
                    new_used = used + (grid[nr][nc] == 1)  # +1 if obstacle
                    if new_used <= k and not visited[nr][nc][new_used]:
                        visited[nr][nc][new_used] = True
                        q.append((nr, nc, new_used, steps + 1))
        # no path found
        return -1