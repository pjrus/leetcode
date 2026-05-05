class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        nums = sorted(nums)
        res = nums[0] + nums[1] + nums[2]
        n = len(nums)
        for i in range(n):
            left = i+1
            right = n-1
            while left < right:
                curr = nums[i] + nums[left] + nums[right]
                if curr == target:
                    return curr
                if abs(curr - target) < abs(res - target):
                    res = curr
                if curr < target:
                    left += 1
                else:
                    right -= 1
        return res
