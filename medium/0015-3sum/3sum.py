class Solution:        
    def threeSum(self,nums):
        nums.sort()
        res = set()
        
        for i in range(len(nums)):
            if nums[i] > 0:
                break
                
            if i > 0 and nums[i] == nums[i - 1]:
                continue
                
            seen = set()
            # Treat the rest of the array as a Two Sum problem
            for j in range(i + 1, len(nums)):
                complement = -nums[i] - nums[j]
                
                if complement in seen:  
                    # Store as a tuple because lists are not hashable (cannot be set elements)
                    res.add((nums[i], complement, nums[j]))
                    
                seen.add(nums[j])
        updatedList = []
        for triplet in res:
            updatedList.append(list(triplet))
        return updatedList
