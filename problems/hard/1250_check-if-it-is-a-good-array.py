from __future__ import annotations
import math

class Solution:
    def isGoodArray(self, nums: list[int]) -> bool:
        # This problem is based on a number theory concept:
        # A sum of 1 can be formed from a subset of numbers with integer coefficients
        # if and only if the greatest common divisor (GCD) of the numbers is 1.
        # This is a direct application of Bézout's identity, which states that
        # for any integers a, b, the set of all integer linear combinations of a and b
        # is exactly the multiples of gcd(a, b). By extension, for a set of numbers,
        # the set of all integer combinations is the multiples of their overall GCD.
        # So we need to check if the GCD of all numbers is 1.
        
        # Compute the GCD of all numbers in the array.
        current_gcd = nums[0]
        for num in nums[1:]:
            # Update GCD using built-in gcd function from math module.
            # math.gcd returns the greatest common divisor of two numbers.
            current_gcd = math.gcd(current_gcd, num)
            
            # Early exit: if GCD becomes 1, we can stop, because the condition
            # is satisfied regardless of remaining numbers.
            if current_gcd == 1:
                return True
        
        # After processing all numbers, check if final GCD is 1.
        # If yes, array is "good" (can form sum 1). Otherwise false.
        return current_gcd == 1