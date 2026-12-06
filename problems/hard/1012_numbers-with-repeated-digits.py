class Solution:
    def numDupDigitsAtMostN(self, n: int) -> int:
        # Convert n to list of its decimal digits
        digits = list(map(int, str(n)))
        L = len(digits)

        # Helper to compute permutations P(n, k) = n!/(n-k)!
        def perm(n: int, k: int) -> int:
            if k > n:
                return 0
            res = 1
            for i in range(n, n - k, -1):
                res *= i
            return res

        # Count all numbers in [1, n] that have NO repeated digits
        count_distinct = 0

        # --- Numbers with fewer digits (length 1 .. L-1) ---
        for length in range(1, L):
            # First digit cannot be 0: 9 choices (1-9)
            # Remaining positions: pick distinct digits from the other 9 digits
            count_distinct += 9 * perm(9, length - 1)

        # --- Numbers with exactly L digits (same length as n) ---
        used = [False] * 10   # track which digits have been used in the prefix
        for i, d in enumerate(digits):
            # Try digits smaller than the current digit of n
            start = 1 if i == 0 else 0   # first digit cannot be 0
            for x in range(start, d):
                if not used[x]:
                    # After fixing digit x at position i, remaining slots
                    # must be filled with distinct digits from the remaining pool
                    remaining_slots = L - i - 1
                    available_digits = 10 - (i + 1)   # digits not used yet
                    count_distinct += perm(available_digits, remaining_slots)

            # If the current digit of n already appeared earlier, no need to continue
            if used[d]:
                break
            used[d] = True

            # If we successfully checked every digit, n itself has all distinct digits
            if i == L - 1:
                count_distinct += 1

        # Answer = total numbers in [1, n] minus those with all distinct digits
        return n - count_distinct