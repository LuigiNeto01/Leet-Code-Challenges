class Solution:
    def minimumAbsDifference(self, arr: list[int]) -> list[list[int]]:
        # Sort the array so that the smallest absolute differences
        # will always be between neighboring elements in the sorted order.
        arr.sort()
        
        min_diff = float('inf')
        result = []
        
        # First pass: find the minimum absolute difference between consecutive elements.
        for i in range(1, len(arr)):
            diff = arr[i] - arr[i - 1]
            if diff < min_diff:
                min_diff = diff
        
        # Second pass: collect all consecutive pairs with the minimum difference.
        for i in range(1, len(arr)):
            if arr[i] - arr[i - 1] == min_diff:
                # Since arr is sorted, arr[i-1] < arr[i] automatically.
                result.append([arr[i - 1], arr[i]])
        
        return result