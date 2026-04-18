class Solution:
    def boxCheck(self, board, rowStart, rowEnd, colStart, colEnd, extraCheck):
            for i in range(rowStart, rowEnd + 1):
                #Going through a row.
                discovered = set()
                for j in range(colStart, colEnd+1):
                    if board[i][j] != ".":
                        #Then board[i]]j] is a number.
                        if board[i][j] not in discovered:
                            discovered.add(board[i][j])
                        else:
                            return False

            for j in range(colStart, colEnd+1):
                #Going through a column.
                discovered = set()
                for i in range(rowStart, rowEnd + 1):
                    if board[i][j] != ".":
                        #Then board[i]]j] is a number.
                        if board[i][j] not in discovered:
                            discovered.add(board[i][j])
                        else:
                            return False

            if extraCheck:
                discovered = set()
                for i in range(rowStart, rowEnd + 1):
                    for j in range(colStart, colEnd + 1):
                        if board[i][j] != ".":
                            if board[i][j] in discovered:
                                return False
                            discovered.add(board[i][j])

            return True

    def isValidSudoku(self, board: List[List[str]]) -> bool:  
        #i in OG box is between 0 to 8
        #First i in top left subbox is between 0 to 2, then second one is between 3 to 5, then 6 to 8

        if not self.boxCheck(board, 0, 8, 0, 8, False):
            return False

        for rowStart in range(0, 9, 3):
            rowEnd = rowStart + 2
            
            for colStart in range(0,9,3):
                colEnd = colStart + 2
                print(rowStart,rowEnd, colStart,colEnd)
                if not self.boxCheck(board, rowStart, rowEnd, colStart, colEnd, True):
                    return False

        return True
