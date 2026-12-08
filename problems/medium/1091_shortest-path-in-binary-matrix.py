from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        # Get the dimension of the square matrix
        n = len(grid)
        
        # Edge case: if start or end cell is blocked, no path possible
        if grid[0][0] == 1 or grid[n-1][n-1] == 1:
            return -1
        
        # If the grid is 1x1 and the only cell is 0, path length is 1
        if n == 1:
            return 1
        
        # 8-directional moves: right, left, down, up, and the 4 diagonals
        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), 
                      (0, 1), (1, -1), (1, 0), (1, 1)]
        
        # BFS queue: each element is (row, col, distance_so_far)
        queue = deque()
        queue.append((0, 0, 1))  # start at (0,0) with distance 1 (counting the start cell)
        
        # Mark start as visited by setting it to 1 (blocked)
        grid[0][0] = 1
        
        # Perform BFS level-order traversal
        while queue:
            r, c, dist = queue.popleft()
            
            # Explore all 8 neighbors
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                
                # Check bounds and if the cell is unvisited (0)
                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0:
                    # If we reached the target, return distance including this cell
                    if nr == n-1 and nc == n-1:
                        return dist + 1
                    
                    # Mark as visited and enqueue
                    grid[nr][nc] = 1
                    queue.append((nr, nc, dist + 1))
        
        # If BFS completes without reaching target, no path exists
        return -1