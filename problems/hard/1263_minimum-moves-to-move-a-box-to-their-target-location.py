from __future__ import annotations
from collections import deque
from typing import List, Tuple

class Solution:
    def minPushBox(self, grid: List[List[str]]) -> int:
        """
        BFS on box positions, with the number of pushes as the cost.
        For each box push, we must verify that the player can reach the
        pushing side of the box without crossing through the box itself.
        We maintain a visited set of (box_row, box_col) to avoid
        reprocessing states that would require at least as many pushes.
        """
        rows = len(grid)
        cols = len(grid[0])

        # Locate S, B, T
        player_start = None
        box_start = None
        target = None
        for r in range(rows):
            for c in range(cols):
                cell = grid[r][c]
                if cell == 'S':
                    player_start = (r, c)
                elif cell == 'B':
                    box_start = (r, c)
                elif cell == 'T':
                    target = (r, c)

        # Movement directions: up, down, left, right
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        # Helper: BFS to check if player can reach target cell without crossing the box
        def can_player_reach(start: Tuple[int, int], target_cell: Tuple[int, int], box_pos: Tuple[int, int]) -> bool:
            """Return True if player can walk from start to target_cell avoiding walls and the box."""
            if start == target_cell:
                return True
            visited = [[False] * cols for _ in range(rows)]
            q = deque([start])
            visited[start[0]][start[1]] = True
            while q:
                r, c = q.popleft()
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    # Check bounds, walls, and the box's current position (treated as obstacle)
                    if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc]:
                        if grid[nr][nc] != '#' and (nr, nc) != box_pos:
                            visited[nr][nc] = True
                            if (nr, nc) == target_cell:
                                return True
                            q.append((nr, nc))
            return False

        # BFS over box states: each state is (box_row, box_col, pushes_so_far)
        # We also need to know player's position relative to the box to perform a push.
        # We'll store the player position needed to push from a given side, but we can
        # recompute it from the state (box_pos, player_pos) encoding. Simpler:
        # State = (box_r, box_c, player_r, player_c) but player moves freely between pushes.
        # However, we only care about pushes count. So we can do BFS over box positions,
        # and for each candidate push direction, verify if the player can get to the pushing side.
        # The player's location after each push is always the box's previous location.
        # We'll use visited = set of (box_r, box_c) but need to differentiate based on
        # pushes? Actually, for shortest number of pushes, we should not revisit a box state
        # if we can reach it with same or fewer pushes. Since BFS processes in order of
        # increasing pushes, first time we see a box position is the minimum pushes to that state.
        # However, player's location may affect ability to push further? But after push,
        # player is always at the box's previous location. So the player position is determined
        # by the box position and the last push direction. But that could vary: if we reach
        # same box position from different previous box positions, the player ends up at different spots.
        # That matters because it can affect the ability to make the next push.
        # So we need to include player's position in visited state. But note the player is always
        # adjacent to the box after a push (box was just pushed away from player).
        # Actually after a push, player stands where the box was. So player_pos = previous box_pos.
        # That means for a given current box position, the player could be at any adjacent
        # cell that the box was previously at. So we need to store (box_r, box_c, player_r, player_c).
        # But the grid is small (max 20x20 = 400 cells), so state space is at most 400*400 = 160k,
        # which is fine.

        # Visited: set of (box_r, box_c, player_r, player_c)
        visited = set()
        q = deque()
        init_state = (box_start[0], box_start[1], player_start[0], player_start[1])
        visited.add(init_state)
        q.append(init_state + (0,))  # (br, bc, pr, pc, pushes)

        while q:
            br, bc, pr, pc, pushes = q.popleft()

            # Check if box at target
            if (br, bc) == target:
                return pushes

            # Try to push the box in four directions
            for dr, dc in dirs:
                # The new box position after push
                nbr = br + dr
                nbc = bc + dc
                # Check bounds and walls for new box position
                if not (0 <= nbr < rows and 0 <= nbc < cols and grid[nbr][nbc] != '#'):
                    continue

                # The player must be at position (br - dr, bc - dc) to push the box in direction (dr, dc)
                # because they need to stand opposite to the push direction.
                push_player_pos = (br - dr, bc - dc)
                # Check push_player_pos is within bounds, not a wall, and not current box position
                if not (0 <= push_player_pos[0] < rows and 0 <= push_player_pos[1] < cols and
                        grid[push_player_pos[0]][push_player_pos[1]] != '#'):
                    continue

                # Check if the player can reach the push position from their current location
                if not can_player_reach((pr, pc), push_player_pos, (br, bc)):
                    continue

                # After push, the player is at the old box position (br, bc)
                new_state = (nbr, nbc, br, bc)
                if new_state not in visited:
                    visited.add(new_state)
                    q.append(new_state + (pushes + 1,))

        # No solution found
        return -1