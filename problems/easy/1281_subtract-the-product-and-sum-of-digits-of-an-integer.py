class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        # Convert the integer to a string to iterate over its digits
        digits_str = str(n)
        prod = 1  # product of digits, start with 1 (neutral for multiplication)
        total_sum = 0  # sum of digits

        for ch in digits_str:
            digit = int(ch)
            prod *= digit
            total_sum += digit

        # Return the difference: product minus sum
        return prod - total_sum