from functools import cmp_to_key
class Solution: 
    def largestNumber(self, arr):
        """
            The brute force approach to this problem would involve making all permutations of the numbers
            and then get the biggest result. This is n!*d complexity, where n is the amount of numbers and d is the amount of digits we have in total. 
        """
        nums = list(map(str, arr)) 
        def compare(a, b):
            if a + b > b + a:
                return -1
            if a + b < b + a:
                return 1
            return 0

        nums.sort(key=cmp_to_key(compare))
        if nums[0] == "0":
            return "0"
        #We are joining a string through the nums list.
        return "".join(nums)
