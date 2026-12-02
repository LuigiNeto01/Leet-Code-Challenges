class Solution:
    def validTicTacToe(self, board: list[str]) -> bool:
        # Count occurrences of X and O
        count_x = sum(row.count('X') for row in board)
        count_o = sum(row.count('O') for row in board)

        # Rule: X goes first, so countX must equal countO or countX = countO + 1
        if not (count_x == count_o or count_x == count_o + 1):
            return False

        # Helper to check if a player has a winning line
        def check_win(player: str) -> bool:
            # Check rows
            for row in board:
                if row == player * 3:
                    return True
            # Check columns
            for col in range(3):
                if all(board[row][col] == player for row in range(3)):
                    return True
            # Check diagonals
            if all(board[i][i] == player for i in range(3)):
                return True
            if all(board[i][2-i] == player for i in range(3)):
                return True
            return False

        win_x = check_win('X')
        win_o = check_win('O')

        # Both cannot win simultaneously
        if win_x and win_o:
            return False

        # If X wins, X must have played last (countX == countO + 1)
        if win_x:
            return count_x == count_o + 1

        # If O wins, O must have played last (countX == countO)
        if win_o:
            return count_x == count_o

        # No winner: counts already valid, so it's reachable
        return True