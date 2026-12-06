class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])

        def dfs(r, c, idx):
            if idx == len(word):
                return True
            if (r < 0 or c < 0 or r >= rows or c >= cols
                    or board[r][c] != word[idx]):
                return False

            # RICORDA DI SEGNARTI LE LETTERE GIà USATE!
            # altrimenti rischio di girarci attorno e tornarci
            tmp = board[r][c]
            board[r][c] = "#"  # segna come usata
            found = (dfs(r+1, c, idx+1) or
                    dfs(r-1, c, idx+1) or
                    dfs(r, c+1, idx+1) or
                    dfs(r, c-1, idx+1))
            board[r][c] = tmp  # backtrack

            return found            

        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True
        return False








