from collections import deque

class Solution:
    def minimumMoves(self, grid: list[list[int]]) -> int:
        n = len(grid)
        start = (0, 0, 0)
        target = (n-1, n-2, 0)

        q = deque()
        q.append(start)
        visited = [[[False for _ in range(2)] for _ in range(n)] for _ in range(n)]
        visited[0][0][0] = True
        steps = 0

        while q:
            for _ in range(len(q)):
                r, c, d = q.popleft()

                if (r, c, d) == target:
                    return steps

                if d == 0:
                    if c + 2 < n and grid[r][c+2] == 0:
                        nr, nc = r, c+1
                        if not visited[nr][nc][0]:
                            visited[nr][nc][0] = True
                            q.append((nr, nc, 0))
                    if r + 1 < n and grid[r+1][c] == 0 and grid[r+1][c+1] == 0:
                        nr, nc = r+1, c
                        if not visited[nr][nc][0]:
                            visited[nr][nc][0] = True
                            q.append((nr, nc, 0))
                    if r + 1 < n and grid[r+1][c] == 0 and grid[r+1][c+1] == 0:
                        if not visited[r][c][1]:
                            visited[r][c][1] = True
                            q.append((r, c, 1))
                else:
                    if c + 1 < n and grid[r][c+1] == 0 and grid[r+1][c+1] == 0:
                        nr, nc = r, c+1
                        if not visited[nr][nc][1]:
                            visited[nr][nc][1] = True
                            q.append((nr, nc, 1))
                    if r + 2 < n and grid[r+2][c] == 0:
                        nr, nc = r+1, c
                        if not visited[nr][nc][1]:
                            visited[nr][nc][1] = True
                            q.append((nr, nc, 1))
                    if c + 1 < n and grid[r][c+1] == 0 and grid[r+1][c+1] == 0:
                        if not visited[r][c][0]:
                            visited[r][c][0] = True
                            q.append((r, c, 0))
            steps += 1

        return -1