class Solution:
        
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #Idea would be to run binary search on every row.
        m = len(matrix)
        n = len(matrix[0])
        low = 0
        high = (n*m-1)

        while (low <= high):
            mid = (low+high)//2
            row = mid//n #n is the amount of columns. Every row can store set amount.
            col = mid%n #finding particular col of row where we are located at.

            if matrix[row][col] == target:
                return True
            elif (matrix[row][col] < target):
                low = mid+1
            else:
                high = mid-1
        return False
