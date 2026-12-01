class Solution:
    def findNumOfValidWords(self, words: list[str], puzzles: list[str]) -> list[int]:
        # Build frequency map of word bitmasks.
        # Each word is represented by a 26-bit integer, where bit i is set if the word contains letter i.
        freq = {}
        for w in words:
            mask = 0
            for ch in w:
                mask |= 1 << (ord(ch) - ord('a'))
            # Count how many words have this exact bitmask.
            freq[mask] = freq.get(mask, 0) + 1

        res = []
        for p in puzzles:
            # Bitmask for all letters in the puzzle.
            puzzle_mask = 0
            for ch in p:
                puzzle_mask |= 1 << (ord(ch) - ord('a'))

            # First letter of the puzzle (required in every valid word).
            first_bit = 1 << (ord(p[0]) - ord('a'))

            # Enumerate all subsets of puzzle_mask that include first_bit.
            # Number of such subsets is 2^(len(puzzle)-1) = 2^6 = 64.
            sub = puzzle_mask
            count = 0
            while sub:
                if sub & first_bit:          # subset must contain the first letter
                    count += freq.get(sub, 0)
                sub = (sub - 1) & puzzle_mask  # next subset

            # Also consider the subset containing only the first letter? 
            # The loop above goes through all non-zero subsets, which includes first_bit only.
            # Zero subset (empty) is invalid because word must contain first letter.
            # So no need to handle separately.
            res.append(count)

        return res