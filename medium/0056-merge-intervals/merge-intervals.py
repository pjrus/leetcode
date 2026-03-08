class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        #Cases of overlapping intervals:
        #(i,k) -> (k,j) && i <= k <= j
        #Other cases include the first interval being wider than the second one and the second interval
        #being part of the first one
        #Another case would be the first interval (before second)
        intervals = sorted(intervals, key = lambda x:(x[0],x[1]))
        res = []
        currentStart = intervals[0][0]
        currentEnd = intervals[0][1] 
        for s,e in intervals[1:]:
            if s > currentEnd: 
                #If start is greater than the current ending point, then we are not overlapping
                res.append([currentStart,currentEnd])
                currentStart = s
                currentEnd = e
            else: 
                #If start is less than or equal to the current ending point, then we are overlapping
                currentEnd = max(currentEnd,e)

        res.append([currentStart,currentEnd])
            
        return res
