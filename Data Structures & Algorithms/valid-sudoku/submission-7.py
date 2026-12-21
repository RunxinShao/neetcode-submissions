class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for i in range(9)]
        cols = [set() for i in range(9)]
        boxs = [set() for i in range(9)]
        for row in range(len(board)):
            for col in range(len(board[0])):
                if board[row][col] != ".":
                    elem = int(board[row][col])
                    if elem not in rows[row] and elem not in cols[col] and elem not in  boxs[(row // 3) *3 + col//3]:
                        rows[row].add(int(board[row][col]))
                        cols[col].add(int(board[row][col]))
                        boxs[(row // 3) *3 + col//3].add(int(board[row][col])) 
                    else:
                        return False
                
        return True