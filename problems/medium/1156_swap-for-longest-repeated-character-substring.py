class Solution:
    def maxRepOpt1(self, text: str) -> int:
        # count total occurrences of each letter
        total = [0] * 26
        # run-length encoding: list of (char_index, length)
        blocks = []
        n = len(text)
        i = 0
        while i < n:
            ch = text[i]
            idx = ord(ch) - ord('a')
            j = i
            while j < n and text[j] == ch:
                j += 1
            length = j - i
            blocks.append((idx, length))
            total[idx] += length
            i = j

        ans = 0

        # Case 1: use a single block or extend it by one extra character from outside
        for idx, length in blocks:
            # length without any swap
            ans = max(ans, length)
            # If there is at least one extra occurrence of this character
            # outside this block, we can swap it with a neighbour to increase
            # the block by 1.
            if total[idx] > length:
                ans = max(ans, length + 1)

        # Case 2: merge two blocks of the same character separated by exactly
        # one different character (gap of length 1)
        m = len(blocks)
        for i in range(m - 2):
            left, mid, right = blocks[i], blocks[i+1], blocks[i+2]
            if left[0] == right[0] and mid[1] == 1:
                c = left[0]
                len1 = left[1]
                len2 = right[1]
                # Without an extra c we can join the two blocks into a run
                # of len1+len2 by swapping a c from one extreme with the gap.
                cur = len1 + len2
                # If there is an extra c outside these two blocks, we can
                # fill the gap with it and obtain len1+len2+1.
                if total[c] > len1 + len2:
                    cur += 1
                ans = max(ans, cur)

        return ans