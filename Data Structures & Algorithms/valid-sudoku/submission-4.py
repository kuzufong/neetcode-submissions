class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [0] * 9
        cols = [0] * 9
        subMat = [0] * 9
        for i in range(9):
            for j in range(9):
                if (board[i][j] == "."):
                    continue
                
                val = int(board[i][j])
                position = 1 << (val - 1)

                if (rows[i] & position) > 0:
                    return False
                rows[i] |= position

                if (cols[j] & position) > 0:
                    return False
                cols[j] |= position

                idx = (i // 3) * 3 + j // 3

                if (subMat[idx] & position) > 0:
                    return False
                subMat[idx] |= position
        return True