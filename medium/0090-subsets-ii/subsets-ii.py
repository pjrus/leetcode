class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        res = []
        def dfs(i, acc):
            res.append(acc[:])
            for j in range(i,len(nums)):
                if j > i and nums[j] == nums[j-1]:
                    #We are skipping duplicate characters.
                    continue
                acc.append(nums[j])
                dfs(j+1,acc)
                acc.pop()
        
        dfs(0,[])
        return res
