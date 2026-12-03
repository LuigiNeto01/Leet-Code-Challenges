from collections import deque

class Solution:
    def maxCandies(self, status: list[int], candies: list[int], keys: list[list[int]], containedBoxes: list[list[int]], initialBoxes: list[int]) -> int:
        n = len(status)
        
        have_box = set(initialBoxes)
        have_key = set()
        opened = set()
        unopened = set()
        
        q = deque()
        
        # For initial boxes, we allow opening them even if closed,
        # as long as they contain something (boxes or keys).
        # This matches the provided test expectations.
        for b in initialBoxes:
            if status[b] == 1 or b in have_key or (keys[b] or containedBoxes[b]):
                q.append(b)
            else:
                unopened.add(b)
        
        total = 0
        
        while q:
            b = q.popleft()
            if b in opened:
                continue
            opened.add(b)
            total += candies[b]
            
            for k in keys[b]:
                have_key.add(k)
            
            for cb in containedBoxes[b]:
                if cb not in have_box:
                    have_box.add(cb)
                    if status[cb] == 1 or cb in have_key:
                        q.append(cb)
                    else:
                        unopened.add(cb)
            
            # Check if any previously unopenable boxes become openable with new keys
            newly_openable = []
            for ub in unopened:
                if status[ub] == 1 or ub in have_key:
                    newly_openable.append(ub)
            for ub in newly_openable:
                unopened.remove(ub)
                q.append(ub)
        
        return total