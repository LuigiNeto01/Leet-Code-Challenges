from typing import List

class Solution:
    def __init__(self):
        self.encoding = []
        self.index = 0
        self.used = 0

    def RLEIterator(self, encoding: List[int]) -> None:
        self.encoding = encoding
        self.index = 0
        self.used = 0

    def next(self, n: int) -> int:
        while n > 0 and self.index < len(self.encoding):
            current_count = self.encoding[self.index]
            remaining = current_count - self.used
            if n <= remaining:
                self.used += n
                return self.encoding[self.index + 1]
            else:
                n -= remaining
                self.index += 2
                self.used = 0
        return -1