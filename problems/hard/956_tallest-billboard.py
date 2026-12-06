from __future__ import annotations
from typing import Dict

class Solution:
    def tallestBillboard(self, rods: list[int]) -> int:
        # dp[diff] = maximum height of the taller side when the difference
        # between the two sides is 'diff'. We start with diff=0, height=0.
        dp: Dict[int, int] = {0: 0}

        for rod in rods:
            # Create a copy to avoid modifying while iterating
            new_dp = dp.copy()
            for diff, taller in dp.items():
                # Option 1: put rod on the taller side → diff increases by rod
                new_diff = diff + rod
                new_taller = taller + rod
                # Update if this gives a better taller height for the new difference
                if new_taller > new_dp.get(new_diff, 0):
                    new_dp[new_diff] = new_taller

                # Option 2: put rod on the shorter side → new diff = |diff - rod|
                # The new taller side height depends on whether the rod makes the
                # shorter side become the new taller side.
                if rod >= diff:
                    # The shorter side becomes taller: new taller = shorter + rod
                    new_taller = taller - diff + rod  # = (taller - diff) + rod
                else:
                    # Taller side remains the same
                    new_taller = taller
                new_diff = abs(diff - rod)
                if new_taller > new_dp.get(new_diff, 0):
                    new_dp[new_diff] = new_taller
            dp = new_dp

        # dp[0] is the maximum height when both sides are equal
        return dp.get(0, 0)