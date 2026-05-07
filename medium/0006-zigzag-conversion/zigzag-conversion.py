class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s

        i = 0
        d = 1

        rowMatrix = [[] for _ in range(numRows)]

        for char in s:
            rowMatrix[i].append(char)
            if i == 0:
                d = 1

            elif i == numRows - 1:
                d = -1
            
            i += d
        
        ret = ''
        for i in range(numRows):
            ret += ''.join(rowMatrix[i])

        return ret
