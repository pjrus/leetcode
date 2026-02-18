class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        currSum = nums[0]
        maxSum = nums[0]
        for i in range(1,len(nums)):
            currSum = max(nums[i], currSum+nums[i])
            maxSum = max(currSum,maxSum)
    
        return maxSum
