class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = [None]*2*len(nums)
        i = 0
        for num in nums:
            ans[i] = nums[i]
            ans[i+len(nums)] = nums[i]
            i += 1
        
        return ans
