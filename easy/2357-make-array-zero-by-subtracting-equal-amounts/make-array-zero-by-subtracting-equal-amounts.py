class Solution:
    def minimumOperations(self, nums):
        # Use a set to store all unique non-zero elements
        unique_non_zero = set()
        
        for num in nums:
            if num != 0:
                unique_non_zero.add(num)
        
        # The number of operations needed is equal to
        # the number of unique positive numbers in the array
        return len(unique_non_zero)
