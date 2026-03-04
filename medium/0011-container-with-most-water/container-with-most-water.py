class Solution:
    def maxArea(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        maxArea = 0
        #container's height will always be capped by the smallest left or smallest right most variable.
        #We move to the shorter side each time.
        while left <= right: 
            width = right - left
            maxHeightLeft = height[left]
            maxHeightRight = height[right]
            area = (min(maxHeightLeft,maxHeightRight)*(width))
            maxArea = max(area,maxArea)
            if maxHeightLeft < maxHeightRight: 
                left += 1 
            else:
                right -= 1        
        return maxArea
