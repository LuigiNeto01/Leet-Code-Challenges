from bisect import bisect_right

class Solution:
    def numSmallerByFrequency(self, queries: list[str], words: list[str]) -> list[int]:
        # Helper: compute frequency of the lexicographically smallest character in s
        def f(s: str) -> int:
            min_char = 'z'   # highest possible lowercase letter
            count = 0
            for ch in s:
                if ch < min_char:
                    min_char = ch
                    count = 1
                elif ch == min_char:
                    count += 1
            return count

        # Precompute f for all words and sort them ascending
        word_freqs = sorted(f(w) for w in words)
        total_words = len(word_freqs)
        result = []

        for q in queries:
            fq = f(q)
            # Number of word frequencies > fq equals total_words minus
            # the number of frequencies <= fq.
            # bisect_right returns the insertion point after any equal values,
            # i.e., the count of elements <= fq.
            cnt = total_words - bisect_right(word_freqs, fq)
            result.append(cnt)

        return result