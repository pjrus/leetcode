class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        m = len(matrix)
        n = len(matrix[0])

        res = []

        UP = 0
        RIGHT = 1
        DOWN = 2 
        LEFT = 3
        direction = RIGHT

        UP_WALL = 0
        RIGHT_WALL = n
        DOWN_WALL = m
        LEFT_WALL = -1

        i = 0
        j = 0
        while len(res) != m*n:
            if direction == RIGHT:
                while j < RIGHT_WALL:
                    res.append(matrix[i][j])
                    j+=1
                #We are 1 past the j boundary, so we decrease j by 1.
                i,j = i+1,j-1
                RIGHT_WALL -= 1
                direction = DOWN
            elif direction == DOWN:
                while i < DOWN_WALL:
                    res.append(matrix[i][j])
                    i+=1
                #i is the row, j is column 
                i,j = i-1, j-1
                DOWN_WALL -= 1
                direction = LEFT

            elif direction == LEFT:
                while j > LEFT_WALL:
                    res.append(matrix[i][j])
                    j-=1
                #i is the row, j is column 
                i,j = i-1, j+1
                LEFT_WALL += 1
                direction = UP
            else:
                while i > UP_WALL:
                    res.append(matrix[i][j])
                    i-=1
                #i is the row, j is column 
                i,j = i+1, j+1
                UP_WALL += 1
                direction = RIGHT

        return res
