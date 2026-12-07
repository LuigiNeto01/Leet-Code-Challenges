from __future__ import annotations

class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        # Stack stores tuples (character, count of consecutive occurrences)
        stack: list[tuple[str, int]] = []

        for ch in s:
            if stack and stack[-1][0] == ch:
                # Same as top: increment count
                char, cnt = stack[-1]
                stack[-1] = (char, cnt + 1)
                # If count reaches k, remove the group
                if stack[-1][1] == k:
                    stack.pop()
            else:
                # Different character: push new group with count 1
                stack.append((ch, 1))

        # Build final string from remaining groups
        return ''.join(char * cnt for char, cnt in stack)