class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])

        def dfs(r, c, k):
            if k == len(word):              # matched every letter
                return True
            if (r < 0 or r >= rows or c < 0 or c >= cols
                    or board[r][c] != word[k]):
                return False

            temp = board[r][c]
            board[r][c] = "#"               # choose: mark visited

            found = (dfs(r + 1, c, k + 1) or    # down
                     dfs(r - 1, c, k + 1) or    # up
                     dfs(r, c + 1, k + 1) or    # right
                     dfs(r, c - 1, k + 1))      # left

            board[r][c] = temp              # un-choose
            return found

        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):            # try every starting cell
                    return True
        return False