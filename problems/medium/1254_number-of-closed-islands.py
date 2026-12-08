from __future__ import annotations

class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:
        # Edge case: empty grid
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])
        # Four directions: down, up, right, left
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        # ---------------------------
        # Helper: iterative DFS to mark an entire connected region of 0's as 1's
        # (i.e., turn it into water)
        # ---------------------------
        def mark(r: int, c: int) -> None:
            stack = [(r, c)]
            grid[r][c] = 1          # mark visited
            while stack:
                x, y = stack.pop()
                for dx, dy in dirs:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 0:
                        grid[nx][ny] = 1
                        stack.append((nx, ny))

        # -------------------------------------------------------
        # Step 1: Remove all 0's that are connected to the border
        #         because they cannot be part of a closed island.
        # -------------------------------------------------------
        # Top and bottom rows
        for j in range(cols):
            if grid[0][j] == 0:
                mark(0, j)
            if grid[rows - 1][j] == 0:
                mark(rows - 1, j)

        # Left and right columns (corners already handled, but repetition is harmless)
        for i in range(rows):
            if grid[i][0] == 0:
                mark(i, 0)
            if grid[i][cols - 1] == 0:
                mark(i, cols - 1)

        # -------------------------------------------------------
        # Step 2: Count the remaining 0's – each connected component
        #         is a closed island.
        # -------------------------------------------------------
        count = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    count += 1
                    # Flood-fill this island to mark it as visited
                    stack = [(i, j)]
                    grid[i][j] = 1
                    while stack:
                        x, y = stack.pop()
                        for dx, dy in dirs:
                            nx, ny = x + dx, y + dy
                            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 0:
                                grid[nx][ny] = 1
                                stack.append((nx, ny))

        return count