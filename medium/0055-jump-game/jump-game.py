class Solution:
    def canJump(self, nums: List[int]) -> bool:
        #The idea behind this is a greedy algorithm 
        mx = 0

        #If the current position is beyond the reachable point, it indicates that further progress is not possible, and reaching the end is not feasible
        for i in range(len(nums)):
            if i > mx:
                return False

            mx = max(mx, i + nums[i])
        
        return True
