class Solution:
    def trap(self, height: List[int]) -> int:
        left,right = 0, len(height)-1
        maxLeft = 0
        maxRight = 0
        trapped = 0

        while left <= right: 
            if height[left] <= height[right]:
                #The left side has a smaller height than the right, so we will move from left as its boundary is limited by the one set by the boundary at the right pointer.
                if height[left] > maxLeft: 
                    maxLeft = height[left]
                else: 
                    #maxLeft > height[left], so water can be trapped from maxLeft point and height[left point]
                    trapped += maxLeft - height[left] 
                
                #We move further into the right from the LHS now
                left += 1
            else:
                #The right side has a smaller height than the left, so we will move from right as its boundary is limited by the one set by the boundary at the left pointer.
                if height[right] > maxRight:
                    maxRight = height[right] 
                else:
                    trapped += maxRight - height[right]
                    #maxRight >height[left], so water can be trapped from maxRight point and the height[right point]
                right -= 1 #We move further to the left from the right hand side. 
        return trapped
