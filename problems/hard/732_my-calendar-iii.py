from __future__ import annotations
from bisect import bisect_left, insort

class MyCalendarThree:
    """Track maximum number of overlapping events (k-booking) after each booking."""

    def __init__(self):
        # Use a sweep line (difference array) approach:
        # We maintain a sorted list of (time, delta_change).
        # At each book() call, we add +1 at start and -1 at end,
        # then sweep through to compute current overlaps.
        self.timeline: list[tuple[int, int]] = []  # sorted list of (time, delta)

    def book(self, startTime: int, endTime: int) -> int:
        # Insert start event: +1 delta (event begins)
        insort(self.timeline, (startTime, 1))
        # Insert end event: -1 delta (event ends)
        insort(self.timeline, (endTime, -1))

        # Sweep through the timeline to find maximum concurrent events
        current = 0
        max_overlap = 0
        for _, delta in self.timeline:
            current += delta
            # Update max overlap after processing each time point
            if current > max_overlap:
                max_overlap = current

        return max_overlap