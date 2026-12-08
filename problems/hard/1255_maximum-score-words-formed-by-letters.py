from __future__ import annotations

class Solution:
    def maxScoreWords(
        self, words: list[str], letters: list[str], score: list[int]
    ) -> int:
        # --- Preprocess: letter availability ---
        # Count how many of each letter we have
        letter_count = [0] * 26
        for ch in letters:
            letter_count[ord(ch) - 97] += 1

        n = len(words)
        # Precompute frequency and total score for each word
        word_freq = []   # list of size-26 lists
        word_score = []  # total score of the word
        for w in words:
            freq = [0] * 26
            total = 0
            for ch in w:
                idx = ord(ch) - 97
                freq[idx] += 1
                total += score[idx]
            word_freq.append(freq)
            word_score.append(total)

        best = 0  # score of the best valid subset (empty set gives 0)

        # --- Try all non‑empty subsets of words (2^n possibilities) ---
        for mask in range(1, 1 << n):
            # Accumulate letter counts and total score for this subset
            used = [0] * 26
            cur_score = 0

            # Add each word whose bit is set
            for i in range(n):
                if (mask >> i) & 1:
                    f = word_freq[i]
                    # Add letter frequencies
                    for j in range(26):
                        used[j] += f[j]
                    cur_score += word_score[i]

            # Check if the subset uses no more than the available letters
            feasible = True
            for j in range(26):
                if used[j] > letter_count[j]:
                    feasible = False
                    break

            if feasible:
                best = max(best, cur_score)

        return best