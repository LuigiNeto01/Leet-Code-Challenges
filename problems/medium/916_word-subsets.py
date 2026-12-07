class Solution:
    def wordSubsets(self, words1: list[str], words2: list[str]) -> list[str]:
        # Step 1: compute the maximum required count for each letter across all words2
        max_needed = [0] * 26
        for b in words2:
            # count frequencies in b
            cnt = [0] * 26
            for ch in b:
                cnt[ord(ch) - 97] += 1
            # update max needed
            for i in range(26):
                if cnt[i] > max_needed[i]:
                    max_needed[i] = cnt[i]
        
        # Step 2: filter words1 that satisfy the required frequencies
        result = []
        for a in words1:
            # count frequencies in a
            cnt_a = [0] * 26
            for ch in a:
                cnt_a[ord(ch) - 97] += 1
            # check if a covers all required letters
            universal = True
            for i in range(26):
                if cnt_a[i] < max_needed[i]:
                    universal = False
                    break
            if universal:
                result.append(a)
        
        return result