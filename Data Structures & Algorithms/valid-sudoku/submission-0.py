#input an array of 9 lists each with 9 strs numbers and dots to rep spaces
#output is bool
#each row >0 <10 no dupe
#each column >0 <10 no dupe
#each of the nine 3x3 sub box must >0 <10 no dupe
#hashset for row and column and 3x3 grid
#

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = collections.defaultdict(set)
        rows = collections.defaultdict(set)
        squares = collections.defaultdict(set) #key = (r/3, c/3)
        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue
                if (board[r][c] in rows[r] or board[r][c] in cols[c] or board[r][c] in squares[(r // 3, c // 3)]):
                    return False
                cols[c].add(board[r][c])
                rows[r].add(board[r][c])
                squares[(r // 3), (c // 3)].add(board[r][c])
        return True

        
        