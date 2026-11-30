class Solution:
    def balancedString(self, s: str) -> int:
        n = len(s)
        target = n // 4
        
        # Count total occurrences of each character
        count = {'Q': 0, 'W': 0, 'E': 0, 'R': 0}
        for ch in s:
            count[ch] += 1
        
        # If already balanced, no replacement needed
        if all(cnt == target for cnt in count.values()):
            return 0
        
        # We'll use a sliding window approach.
        # The window will be the substring we replace.
        # While we are inside the window, we temporarily "remove" those characters
        # from the total count. The remaining characters (outside window)
        # must have counts <= target for us to be able to balance by replacing
        # the window with the needed characters.
        
        left = 0
        min_len = n  # start with maximum possible length
        
        # Expand right pointer
        for right in range(n):
            # Decrease count of character entering the window
            # (we can replace it, so it doesn't need to be balanced)
            count[s[right]] -= 1
            
            # Shrink window from left as much as possible while condition holds
            # Condition: all characters outside the window have count <= target
            while left <= right and all(count[ch] <= target for ch in 'QWER'):
                # Current window is valid, update minimum length
                min_len = min(min_len, right - left + 1)
                
                # Move left pointer: character leaves the window
                # Add its count back (it must be balanced outside window)
                count[s[left]] += 1
                left += 1
        
        return min_len