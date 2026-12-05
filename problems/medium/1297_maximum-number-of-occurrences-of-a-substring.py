class Solution:
    def maxFreq(self, s: str, maxLetters: int, minSize: int, maxSize: int) -> int:
        # If minSize is larger than the string, no substrings exist
        if minSize > len(s):
            return 0
        
        from collections import defaultdict
        
        substring_count = defaultdict(int)
        max_occurrences = 0
        
        char_freq = defaultdict(int)
        unique_count = 0
        
        # First window
        for i in range(minSize):
            c = s[i]
            if char_freq[c] == 0:
                unique_count += 1
            char_freq[c] += 1
        
        if unique_count <= maxLetters:
            substring = s[:minSize]
            substring_count[substring] += 1
            max_occurrences = max(max_occurrences, substring_count[substring])
        
        # Slide the window
        for i in range(1, len(s) - minSize + 1):
            left_char = s[i - 1]
            char_freq[left_char] -= 1
            if char_freq[left_char] == 0:
                unique_count -= 1
            
            right_char = s[i + minSize - 1]
            if char_freq[right_char] == 0:
                unique_count += 1
            char_freq[right_char] += 1
            
            if unique_count <= maxLetters:
                substring = s[i:i + minSize]
                substring_count[substring] += 1
                max_occurrences = max(max_occurrences, substring_count[substring])
        
        return max_occurrences