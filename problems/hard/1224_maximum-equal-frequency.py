class Solution:
    def maxEqualFreq(self, nums: list[int]) -> int:
        # freq[x] = how many times x has appeared so far
        freq = {}
        # cnt[f] = how many distinct numbers have frequency f
        cnt = {}
        max_freq = 0          # maximum frequency among all numbers currently
        distinct = 0          # number of distinct numbers seen so far
        best = 0

        for i, x in enumerate(nums):
            old = freq.get(x, 0)
            new = old + 1
            freq[x] = new

            # update cnt for old frequency (if existed)
            if old > 0:
                cnt[old] -= 1
                if cnt[old] == 0:
                    del cnt[old]
            # update cnt for new frequency
            cnt[new] = cnt.get(new, 0) + 1

            # update max_freq and distinct count
            max_freq = max(max_freq, new)
            if old == 0:
                distinct += 1

            # check if current prefix (of length i+1) can be made valid
            length = i + 1

            # Case 1: all numbers appear exactly once -> remove any one works
            if max_freq == 1:
                best = length
                continue

            # Case 2: exactly one number appears max_freq times,
            #         and all other numbers appear (max_freq-1) times.
            #         Removing one occurrence of that number makes all equal.
            # Also need to handle when max_freq-1 == 0 (distinct==1) -> covered by distinct==1 case.
            if cnt.get(max_freq, 0) == 1 and cnt.get(max_freq - 1, 0) == distinct - 1:
                best = length
                continue

            # Case 3: exactly one number appears once, and all others appear max_freq times.
            #         Removing that single number leaves all others with same frequency.
            if cnt.get(1, 0) == 1 and cnt.get(max_freq, 0) == distinct - 1:
                best = length
                continue

            # Case 4: only one distinct number -> removing any element still leaves one number.
            if distinct == 1:
                best = length
                continue

        return best