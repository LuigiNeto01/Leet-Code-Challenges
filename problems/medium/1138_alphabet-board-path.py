from __future__ import annotations

class Solution:
    def alphabetBoardPath(self, target: str) -> str:
        # Map each letter to its (row, col) on the board
        # board rows: 0:abcde, 1:fghij, 2:klmno, 3:pqrst, 4:uvwxy, 5:z (only col 0)
        pos = {}
        for i in range(26):
            ch = chr(ord('a') + i)
            row = i // 5   # integer division to get row index
            col = i % 5    # remainder gives column index
            pos[ch] = (row, col)
        
        result = []
        cur_row, cur_col = 0, 0  # start at 'a'
        
        for ch in target:
            target_row, target_col = pos[ch]
            
            # Special handling needed for 'z' because it's isolated at bottom-left.
            # The key edge case: if we are moving to or from 'z', we cannot move left/right
            # when on row 5 (the 'z' row), because board[5] only has column 0.
            # Strategy: move up first if we need to go to 'z' (target is 'z'), because
            # from 'z' we can only go up (U) to row 4 before moving left/right.
            # Similarly, after leaving 'z', we already moved up first in the previous step.
            
            # If we are currently at 'z' (row 5) and target is not 'z', 
            # we must move up before any left/right moves.
            if cur_row == 5 and target_row != 5:
                # Move up first to leave the bottom row
                up_moves = cur_row - target_row
                result.append('U' * (cur_row - 4))  # move up to row 4
                cur_row = 4
            
            # Now handle horizontal moves first, then vertical.
            # But to avoid moving off the board when on row 5 (only col 0), 
            # we handle horizontal moves before vertical when going to 'z'.
            # Strategy for rows 0-4: horizontal first, then vertical (works fine).
            # For row 5 (only col 0), vertical first then horizontal.
            
            if target_row == 5:
                # Destination is 'z' (row 5). Must go vertical first, then horizontal
                # because on row 5 we can only be at col 0.
                # Vertical moves first
                if cur_row < target_row:
                    result.append('D' * (target_row - cur_row))
                else:
                    result.append('U' * (cur_row - target_row))
                cur_row = target_row
                
                # Horizontal moves
                if cur_col < target_col:
                    result.append('R' * (target_col - cur_col))
                elif cur_col > target_col:
                    result.append('L' * (cur_col - target_col))
                cur_col = target_col
            else:
                # Destination is in rows 0-4: horizontal first, then vertical
                # Horizontal moves
                if cur_col < target_col:
                    result.append('R' * (target_col - cur_col))
                elif cur_col > target_col:
                    result.append('L' * (cur_col - target_col))
                cur_col = target_col
                
                # Vertical moves
                if cur_row < target_row:
                    result.append('D' * (target_row - cur_row))
                elif cur_row > target_row:
                    result.append('U' * (cur_row - target_row))
                cur_row = target_row
            
            # Add the '!' to pick the letter
            result.append('!')
        
        return ''.join(result)