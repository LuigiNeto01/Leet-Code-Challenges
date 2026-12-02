from __future__ import annotations

class Solution:
    def sampleStats(self, count: list[int]) -> list[float]:
        total = sum(count)
        # minimum
        min_val = next(i for i in range(256) if count[i] > 0)
        # maximum
        max_val = next(i for i in range(255, -1, -1) if count[i] > 0)
        # mean
        total_sum = sum(i * count[i] for i in range(256))
        mean = total_sum / total
        # mode
        mode = max(range(256), key=lambda i: count[i])
        # median
        # positions (0‑indexed)
        pos1 = (total - 1) // 2   # first middle for even, middle for odd
        pos2 = total // 2         # second middle for even, same as pos1 for odd
        cum = 0
        first_val = None
        second_val = None
        for v in range(256):
            cum += count[v]
            if first_val is None and cum > pos1:
                first_val = v
            if cum > pos2:
                second_val = v
                break
        if total % 2 == 1:
            median = float(second_val)
        else:
            median = (first_val + second_val) / 2.0
        return [float(min_val), float(max_val), mean, median, float(mode)]