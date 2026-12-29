class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = {}
        cols = {}
        square = {}

        for i in range(9):
            rows[i] = set()
            cols[i] = set()
            square[(i // 3, i % 3)] = set()

        for col in range(9):           
            for row in range(9):
                num = board[row][col]
                if num == '.': continue
                
                if num in rows[row] or num in cols[col] \
                or num in square[(row // 3, col // 3)]:
                    return False
                else:
                    rows[row].add(num)
                    cols[col].add(num)
                    square[(row // 3, col // 3)].add(num)
        return True